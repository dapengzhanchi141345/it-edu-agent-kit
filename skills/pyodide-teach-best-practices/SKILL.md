---
name: pyodide-teach-best-practices
description: >
  开发基于 Pyodide 的初中信息科技 Python 自学教学系统时的最佳实践指南。 覆盖 Pyodide v0.25
  API（runPythonAsync、globals、stdout捕获、input模拟）、 CodeMirror 5
  多编辑器管理、教育平台错误处理和题型设计。 当处理单 HTML 文件的 Python 在线教学系统、浏览器内执行 Python 代码、 或修复
  Pyodide 相关 Bug 时，应加载此技能。
agent_created: true
disable: true
---

# Pyodide Teach Best Practices

## Overview

开发基于 Pyodide + CodeMirror 的 Python 在线教学系统时，若未遵循正确 API 用法会导致：
- `input()` 在 Pyodide 中永久挂起
- 多行 `print()` 输出只显示最后一行（`setStdout` 覆盖问题）
- CodeMirror 编辑器在 Tab 切换后空白（`refresh()` 时机错误）
- 第三方库在 Pyodide 中不可用（matplotlib/pygame/requests 等）

本技能提供上述所有问题的标准解决方案，确保教育平台的代码执行功能可靠、友好。

---

## 0. 快速决策树

遇到 Python 在线教学系统问题时，按此顺序排查：

```
用户点"运行"后
  │
  ├── 浏览器无响应 / 卡死？
  │   ├── 检查 input() 是否 mock？           → 第2节
  │   └── 检查是否有无限循环？                → 第5.3节
  │
  ├── 输出只显示一部分？
  │   ├── 只显示最后一行 print 的内容？        → 第1.1节（StringIO替换setStdout）
  │   └── 只显示第一行？检查是否延迟输出       → 第1.1节
  │
  ├── 代码编辑区空白/点不了？
  │   ├── Tab切换后编辑器不可见？              → 第4.2节（refresh时机）
  │   └── 第二次打开同一课编辑器已失效？       → 第4.3节（重复初始化）
  │
  ├── 报 ImportError？
  │   ├── 第三方库在 Pyodide 中可用？           → 第3.1-3.3节
  │   ├── 不可用 → 需 mock 或替换              → 第3.4节
  │   └── 可用 → 用 loadPackage 加载           → 第3.5节
  │
  ├── 报错信息太吓人（初中生看不懂）？
  │   ├── 原始 Python traceback？               → 第5.2节（友好翻译）
  │   └── 需要显示行号和上下文？               → 第5.1节
  │
  └── 一切正常但用户体验差？
      ├── Pyodide 加载太慢？                   → preload + 加载动画
      └── 进度没保存？                         → 第6.2节
```

---

## 1. Pyodide stdout/stderr 捕获

### 1.1 推荐方案：StringIO + exec()（替代 setStdout）

```javascript
// 在 rc() / rce() 函数中使用
pyodide.globals.set("_uc", code);
const result = await pyodide.runPythonAsync([
    'import sys, io',
    '_buf = io.StringIO()',
    '_old_out, _old_err = sys.stdout, sys.stderr',
    'sys.stdout = sys.stderr = _buf',
    'try:',
    '    exec(_uc)',
    'except Exception as e:',
    "    print('错误:' + type(e).__name__ + ': ' + str(e))",
    'sys.stdout, sys.stderr = _old_out, _old_err',
    '_buf.seek(0)',
    '_x = _buf.read()',
    "_x if _x.strip() else '执行完毕'",
].join('\n'));
out.textContent = result;
```

**为什么：** `setStdout({batched: fn})` 在 Pyodide v0.25 中已弃用，且 `batched` 回调只是按批次接收字符串，多行 `print()` 时 `out.textContent = t` 的覆盖操作会导致只显示最后一行。StringIO 方案捕获全部输出，在 try/except 保护下一次性返回，简单可靠。

### 1.2 setStdout 的正确用法（如仍需要）

```javascript
pyodide.setStdout({ batched: (msg) => { output += msg + '\\n'; } });
pyodide.setStderr({ batched: (msg) => { output += '错误: ' + msg + '\\n'; } });
// 恢复默认
pyodide.setStdout();
```

---

## 2. input() 在 Pyodide 中的处理

### 2.1 推荐方案：全局 mock（最简单）

在 Pyodide 初始化时注入：
```javascript
await window.pyodide.runPythonAsync(
    "import sys,builtins;builtins.input=lambda p='':'test_value'"
);
```

### 2.2 更灵活的方案：setStdin 处理器

```javascript
const inputs = ["小明", "18", "爱好编程", "85", "90"];
let idx = 0;
pyodide.setStdin({
    stdin: () => inputs[idx++],
    isatty: false
});
```

### 2.3 在 Python 侧 mock sys.stdin

```python
import sys
from io import StringIO
sys.stdin = StringIO("小明\\n18\\n爱好编程\\n")
```

---

## 3. 第三方库在 Pyodide 中的可用性

### 3.1 预编译可用（直接 micropip install）
- numpy, scipy, pandas, matplotlib, scikit-learn
- pillow, sympy, regex, pytz, cryptography

### 3.2 micropip 可用（纯 Python wheel）
- requests, rich, click, colorama, dateutil, pytz

### 3.3 不可用
- ❌ turtle（Pyodide 已从标准库移除）
- ❌ tkinter（已移除）
- ❌ threading / socket（WASM 架构限制）
- ❌ OpenCV、TensorFlow、PyTorch（C++ 扩展未编译）
- ❌ flask / http.server（依赖 socket）

### 3.4 处理不可用库的方案

**方案 A：注入 Mock 模块（推荐）**
在 Pyodide 初始化时注入 mock，使 import 成功但调用静默：
```python
import sys
class _Mock:
    def __getattr__(self, name): return _Mock()
    def __call__(self, *args, **kwargs): return None
_m = _Mock()
for lib in ['matplotlib', 'matplotlib.pyplot', 'pygame', 'requests',
            'qrcode', 'sklearn', 'sklearn.neighbors', 'microbit']:
    sys.modules[lib] = _m
```

**方案 B：替换为内置模块（更好的教学体验）**
- matplotlib → 文字柱状图（`█` 字符）
- pygame → 文字冒险游戏（`print()` + `input()`）
- requests → `urllib.request`
- qrcode → `base64.b64encode()`

### 3.5 使用 micropip 安装包

```javascript
// 安装单个包
await pyodide.loadPackage(['numpy', 'matplotlib']);
// 或自动检测 import 并安装
await pyodide.loadPackagesFromImports("import numpy; import pandas");
```

---

## 4. CodeMirror 5 多编辑器管理

### 4.1 编辑器管理器类

```javascript
class EditorManager {
    constructor() { this.editors = new Map(); }

    create(id, textarea, options) {
        // 先检查 textarea 本身是否已初始化
        if (textarea.cmInited) return this.editors.get(id);
        // 若已存在该 id 的编辑器则先销毁
        if (this.editors.has(id)) this.destroy(id);
        const editor = CodeMirror.fromTextArea(textarea, options);
        textarea.cmInited = true;
        this.editors.set(id, editor);
        return editor;
    }

    getValue(id) {
        const e = this.editors.get(id);
        if (e) return e.getValue();
        const t = document.getElementById(id);
        return t ? t.value : '';
    }

    setValue(id, val) {
        const e = this.editors.get(id);
        const t = document.getElementById(id);
        if (t) t.value = val;
        if (e) e.setValue(val);
    }

    refresh(id) {
        const e = this.editors.get(id);
        if (e) setTimeout(() => e.refresh(), 50);
    }

    refreshAll() {
        this.editors.forEach(e => setTimeout(() => e.refresh(), 50));
    }

    destroy(id) {
        const e = this.editors.get(id);
        if (e) { e.toTextArea(); this.editors.delete(id); }
    }
}
```

### 4.2 refresh() 的正确时机

- 必须在容器**已经可见且有有效宽高**时调用
- `display:none` 的元素调 refresh() 无效果
- 推荐：`setTimeout(() => editor.refresh(), 50)` 等待渲染完成
- 最佳：引入 `autorefresh` addon：`autoRefresh: true`
- 替代方案：用 `position: absolute; left: -9999px` 隐藏而非 `display:none`

### 4.3 重复初始化防护

```javascript
function initEditor(id, options) {
    const ta = document.getElementById(id);
    if (!ta || ta.cmInited) return;
    const editor = CodeMirror.fromTextArea(ta, options);
    ta.cmInited = true;  // 标记已初始化
    return editor;
}
```

### 4.4 setValue 后保留光标位置

```javascript
const cursor = editor.getCursor();
editor.setValue(newValue);
editor.setCursor(cursor);
```

### 4.5 快捷键绑定

```javascript
extraKeys: {
    "Ctrl-Enter": function(cm) { handleRun(cm.getValue()); },
    "Cmd-Enter":  function(cm) { handleRun(cm.getValue()); }
}
```

### 4.6 注意反模式

- ❌ `for(var k in window.cmEditors)` — `for...in` 会遍历原型链，应改用 `Map.forEach()` 或 `Object.values().forEach()`
- ❌ 在 `display:none` 容器创建编辑器后再 refresh — 应该在容器可见后创建
- ❌ 一个 textarea 被多次初始化 — 必须检查并防止

---

## 5. 教育平台错误处理

### 5.1 错误分级

```
用户代码
  → 语法错误: 显示行号 + 中文提示（"第X行少了一个冒号"）
  → 运行时错误: 友好翻译（"变量'x'未定义"）
  → 输出比对: 期望 vs 实际
  → 执行成功: 显示结果
```

### 5.2 友好错误翻译示例

| Python 错误 | 初中生友好提示 |
|-------------|---------------|
| `NameError: name 'x' is not defined` | "变量 'x' 还没有定义。可能拼写错了？或忘记赋值了？" |
| `TypeError: 'NoneType' object is not subscriptable` | "这个变量是空的，不能使用 [] 取值。检查一下函数是否返回了值？" |
| `IndexError: list index out of range` | "列表下标越界！有 N 个元素，下标范围是 0~N-1。" |
| `SyntaxError: invalid syntax` | "第 X 行有语法错误。检查是否漏了冒号或括号不配对。" |
| `IndentationError` | "缩进有问题。同一层代码要对齐。" |

### 5.3 无限循环保护

```javascript
// 设置超时中断（需要 SharedArrayBuffer）
// ⚠️ 限制：SharedArrayBuffer 要求服务器响应头设置：
//   Cross-Origin-Opener-Policy: same-origin
//   Cross-Origin-Embedder-Policy: require-corp
// 在 file:// 协议或 GitHub Pages 默认配置下不可用
const buf = new Int32Array(new SharedArrayBuffer(16));
pyodide.setInterruptBuffer(buf);
setTimeout(() => { buf[0] = 1; }, 10000); // 10秒超时

// 清除中断
pyodide.setInterruptBuffer(undefined);
```

**若无法设置 COOP/COEP 头**（如单 HTML 文件本地打开），可用 Web Worker 执行代码替代：
```javascript
// 在 Web Worker 中执行可被终止
const worker = new Worker('code-runner.js');
worker.postMessage(code);
setTimeout(() => worker.terminate(), 10000); // 强制终止
```

---

## 6. 单 HTML 文件架构

### 6.1 课程数据结构

```javascript
const COURSE = {
  units: [
    {
      id: "u1", title: "单元标题",
      lessons: [
        { id: "1-1", title: "课时", type: "concept" | "quiz" | "coding",
          content: "...",          // 概念讲解
          ce: "print('code')",     // 示例代码
          mq: [{ q: "问题", o: ["A.选项", "B.选项"], a: "A", r: "解析" }],
          cg: [{ t: "标题", d: "描述", tp: "模板代码", s: "参考答案", r: "解析" }]
        }
      ]
    }
  ]
};
```

### 6.2 存储策略

| 数据 | 存储 | 原因 |
|------|------|------|
| 当前进度 | localStorage | 键值对，读写快 |
| 学习记录/代码快照 | IndexedDB | 结构化，量大 |
| 用户设置 | localStorage | 读写频繁 |
| 测验成绩 | IndexedDB | 需统计 |

### 6.3 题型交互流程

```
概念讲解 → 选择题(2-3题,即时反馈) → 实操题(1-2题,渐近提示) → 单元小结
```

---

## 7. 快速检查清单

当实现或修复 Python 在线教学系统时，逐一检查：

- [ ] `input()` 是否已配置 stdin 或 mock？（否则会挂起）
- [ ] stdout 是否用 StringIO + exec() 捕获？（而非 setStdout 覆盖）
- [ ] 所有 `globals.get()` 是否对应 `.destroy()`？（避免 PyProxy 内存泄漏）
- [ ] CodeMirror 编辑器是否有 `cmInited` 防重复初始化？
- [ ] Tab 切换后是否 `refresh()` 所有可见编辑器？
- [ ] 第三方库导入在 Pyodide 中是否可用？（不可用则用 mock 模块）
- [ ] 错误信息对初学者是否友好？
- [ ] 无限循环是否有超时保护？
- [ ] 编辑器实例是否用 Map/对象管理，而非全局散乱变量？

---

## 8. 典型错误档案（真实 Bug 案例）

以下是在 `Python自学教学系统_v2` 中真实出现的 Bug，对应本技能的修复方案：

| # | 症状 | 根因 | 修复方案 | 对应章节 |
|---|------|------|----------|---------|
| 1 | 点击运行后浏览器无响应 | `input()` 在 Pyodide 中无 stdin 可用，永久阻塞 | 注入 `builtins.input = lambda p='': 'test_value'` | 第2节 |
| 2 | 多行 `print()` 只显示最后一行 | `pyodide.setStdout({batched: fn})` 在每批回调中用 `=` 覆盖输出 | 改为 StringIO 整批捕获或 `+=` 追加 | 第1.1节 |
| 3 | `import matplotlib` 报错 | Pyodide 无 matplotlib 预加载 | 注入 mock 模块或替换为文字版 | 第3.4节 |
| 4 | Tab 切换后编辑器显示空白 | CodeMirror 在 `display:none` 容器中初始化为 0 尺寸 | 切换到可见 Tab 后 `setTimeout(() => editor.refresh(), 50)` | 第4.2节 |
| 5 | 第二次进入同一课编辑器失效 | 同一个 textarea 被 `fromTextArea` 多次初始化 | 用 `ta.cmInited` 标记防重复 | 第4.3节 |
| 6 | `for(var k in window.cmEditors)` 遍历溢出 | `for...in` 遍历到原型链上的属性 | 改用 `Map.forEach()` 或 `Object.values()` | 第4.6节 |
| 7 | Python 报错信息初中生看不懂 | 原始 traceback 展示给零基础学生 | 用 try/except 包 + 中文错误映射 | 第5.2节 |
| 8 | 输出区域为空但代码已执行 | 只有 print() 输出，无返回值显示 | `x if x.strip() else '执行完毕'` | 第1.1节 |
| 9 | `setStdout` 在新版 Pyodide 不工作 | v0.25+ 弃用旧 API | 改用对象形式或 StringIO 方案 | 第1.1节 |
| 10 | 进度保存后刷新丢失 | localStorage 键名冲突或未序列化 | 统一用 `JSON.parse/stringify` + 键名前缀 | 第6.2节 |

---

## 9. 关键 API 速查表

### Pyodide v0.25 vs 旧版 API 变化

| 功能 | 旧版（v0.24-） | 新版（v0.25+） | 推荐方案 |
|------|---------------|---------------|---------|
| stdout 捕获 | `pyodide.setStdout(fn)` | `pyodide.setStdout({batched: fn})` | StringIO + exec() |
| 变量传递 | `pyodide.globals['key'] = val` | `pyodide.globals.set('key', val)` | `globals.set()/get()` |
| 模块注入 | 操作 `sys.modules` | `pyodide.registerJsModule(name, mod)` | `registerJsModule` |
| 异步执行 | `pyodide.runPythonAsync(code)` | 同，但返回值处理更严格 | `runPythonAsync` + `globals.set` |

### 变量类型转换速查

```javascript
// Python list → JS: 自动转为 Array (浅层)
const arr = pyodide.runPython("[1, 2, 3]");     // [1, 2, 3]

// Python dict → JS: PyProxy, 需 toJs()
const dict = pyodide.runPython("{'a': 1}").toJs(); // {a: 1}

// 嵌套对象深转换
const deep = pyodide.runPython("{'a': [1, {'b': 2}]}").toJs({depth: 2});

// JS → Python: 自动转换，复杂对象用 toPy()
const jsobj = {x: 1, y: [2, 3]};
pyodide.globals.set("data", pyodide.toPy(jsobj));
```

---

## Resources

### references/

- `pyodide_api.md` — Pyodide v0.25 API 速查（setStdout/globals/registerJsModule/input 等详细代码示例）
- `teaching_patterns.md` — 教育平台课程设计模式和题型交互细节

### 跨技能关联

本技能与以下技能配合使用效果最佳：
- 信息科技教学团 V5.0（`it-edu-team`）— 课程设计 + 编程教学整体架构
- 前端开发技能（`frontend-dev`）— 单 HTML 文件 UI 美化
- 配色设计技能（`visualizer-color-master`）— 教育平台视觉系统
