# Pyodide v0.25 API 速查

## 核心执行

```javascript
// 同步执行，返回最后表达式的值
const result = pyodide.runPython("1 + 1");  // 2

// 异步执行，支持 await
await pyodide.runPythonAsync("import js; await js.fetch('/data')");

// 传递自定义 globals 隔离作用域
const g = pyodide.toPy({});
pyodide.runPython("x = 42", { globals: g });
// g.x = 42，但全局未污染
```

## 变量传递 (JS ↔ Python)

```javascript
// JS → Python
pyodide.globals.set("name", "Alice");
pyodide.runPython("print(name)");  // Alice

// Python → JS
pyodide.runPython("def add(a,b): return a+b");
const addFn = pyodide.globals.get("add");
const result = addFn(3, 4);   // 7
addFn.destroy();              // ⚠️ 必须手动销毁 PyProxy！

// Python dict → JS
const dictProxy = pyodide.runPython("{'a': 1, 'b': [2, 3]}");
const jsObj = dictProxy.toJs({depth: 2});  // {a: 1, b: [2, 3]}
dictProxy.destroy();

// 复杂 JS 对象 → Python
const data = { users: ['Alice', 'Bob'], count: 2 };
pyodide.globals.set("data", pyodide.toPy(data));

// 导入 Python 模块
const math = pyodide.pyimport("math");
math.cos(math.pi);  // -1
```

## stdout/stderr 捕获

```javascript
// 推荐：Python 侧 StringIO 重定向
pyodide.globals.set("_code", userCode);
const output = await pyodide.runPythonAsync(`
import sys, io
_buf = io.StringIO()
sys.stdout = sys.stderr = _buf
try:
    exec(_code)
except Exception as e:
    print(f"错误: {type(e).__name__}: {e}")
sys.stdout, sys.stderr = sys.__stdout__, sys.__stderr__
_buf.seek(0)
_result = _buf.read()
_result if _result.strip() else "执行完毕"
`);

// v0.25 标准 API（备选）
pyodide.setStdout({ batched: (msg) => output += msg + "\n" });
pyodide.setStderr({ batched: (msg) => output += "错误: " + msg + "\n" });
// 恢复默认
pyodide.setStdout();
```

## input() 处理

```javascript
// 方案1：全局 mock（推荐给教学系统）
await pyodide.runPythonAsync(
    "import builtins; builtins.input = lambda p='': 'test_value'"
);

// 方案2：setStdin 处理器
const inputs = ["Alice", "18", "Beijing"];
let idx = 0;
pyodide.setStdin({
    stdin: () => inputs[idx++],  // 每次调用 input() 返回下一个值
    isatty: false
});

// 方案3：Python 侧 mock sys.stdin
await pyodide.runPythonAsync(
    "import sys\nfrom io import StringIO\nsys.stdin = StringIO('test\\n')"
);
```

## 模块注入

```javascript
// 推荐：registerJsModule（干净、可逆）
pyodide.registerJsModule("mylib", {
    version: "1.0",
    greet: (name) => "Hello " + name,
    data: [1, 2, 3]
});
// Python 中: from mylib import greet
// 取消注册
pyodide.unregisterJsModule("mylib");

// 备选：操作 sys.modules
await pyodide.runPythonAsync("""
import sys
class Mock:
    def __getattr__(self, n): return Mock()
    def __call__(self, *a, **kw): return None
sys.modules['unavailable_lib'] = Mock()
""");
```

## 包管理

```javascript
// 预加载预编译包
await pyodide.loadPackage(['numpy', 'matplotlib']);

// 自动检测 import 并安装
const code = "import pandas; import numpy";
await pyodide.loadPackagesFromImports(code);

// micropip 安装纯 Python 包
const micropip = pyodide.pyimport("micropip");
await micropip.install("rich");
```

## 错误处理

```javascript
// 基本错误捕获
try {
    await pyodide.runPythonAsync("1/0");
} catch(e) {
    console.log(e.type);     // "ZeroDivisionError"
    console.log(e.message);  // "division by zero"
}

// 获取完整 Python traceback
try {
    await pyodide.runPythonAsync("1/0");
} catch(e) {
    // 在 Python 侧转换
    const tb = await pyodide.runPythonAsync("""
import traceback, sys
''.join(traceback.format_exception(sys.last_type, sys.last_value, sys.last_traceback))
    """);
    console.log(tb);
}
```

## 中断/超时

```javascript
// 设置中断缓冲区（需要 SharedArrayBuffer）
const buf = new Int32Array(new SharedArrayBuffer(16));
pyodide.setInterruptBuffer(buf);
setTimeout(() => { buf[0] = 1; }, 10000);  // 10秒超时

// 清除中断
pyodide.setInterruptBuffer(undefined);
```

## 版本兼容提醒

| API | v0.24 | v0.25+ |
|-----|-------|--------|
| `setStdout(fn)` | ✅ | ❌ 需 `{batched: fn}` |
| `globals['key'] = val` | ✅ | ❌ 需 `globals.set()` |
| `registerJsModule` | ✅ | ✅ |
| `loadPackagesFromImports` | ✅ | ✅ |
| `setInterruptBuffer` | ❌ | ✅ 新增 |
