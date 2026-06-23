# 教育平台课程设计模式

## 题型交互流程

```
课程单元开始
  │
  ├── 概念讲解（图文 + 代码示例）
  │   └── 知识卡片：标题 + 正文（可内嵌代码高亮）
  │
  ├── 选择题（2-3题，单选，即时反馈）
  │   ├── 答对 → 绿色 ✓ + "正确！" + 进入下一题/实操
  │   └── 答错 → 红色 ✗ + 答案解析 + 可选重做
  │
  ├── 实操题（1-2题，渐进式提示）
  │   ├── ① 显示题目描述和要求
  │   ├── ② 学生编写代码（CodeMirror 编辑器）
  │   ├── ③ 点击"运行" → StringIO 捕获输出 → 显示在输出区
  │   ├── ④ 可选查看"提示"（逐条递进）
  │   └── ⑤ 可选查看"参考答案"
  │
  ├── 单元小结
  │   └── 本章知识点回顾 + 完成状态
  │
  └── 导航
      ├── 上一课 / 下一课
      └── Tab 切换：知识学习 / 实例操作 / 课后练习
```

## 选择题数据结构

```javascript
{
  q: "以下哪个可以正确输出 'Hello'？",
  o: [
    "A. print(Hello)",          // 常见错误：漏引号
    "B. print('Hello')",        // 正确答案
    "C. PRINT('Hello')",        // 常见错误：大写函数名
    "D. printf('Hello')"        // 常见错误：C语言函数
  ],
  a: "B",                       // 正确答案索引
  r: "Python 3 中 print() 是输出函数，" +
     "字符串需要用引号括起来。" +
     "函数名是全部小写的。"
}
```

**设计原则**：4个选项中包含 1-2 个典型的"初学者错误"，让错误选项也有"教学价值"。

## 实操题数据结构

```javascript
{
  t: "输出个人信息",               // 标题（简短）
  d: "用 print() 输出你的姓名和年龄", // 题目描述（带代码提示）
  tp: "print(\"姓名\")\nprint(12)",  // 模板代码（学生初始看到的内容）
  s: "print(\"张三\")\nprint(12)",    // 参考答案
  r: "print() 可以输出字符串和数字。"  // 解析（为什么这样写）
}
```

**设计原则**：
- 模板代码（tp）包含足够的框架让学生填空
- 参考答案（s）是可正常运行的完整代码
- 解析（r）解释核心概念

## 渐进式提示系统

```javascript
// 每个课时定义 3 级提示，学生逐级查看
const HINTS = {
  "lesson-1-1": [
    "提示1：print() 函数用于在屏幕上输出文字",
    "提示2：输出的文字需要用引号（' ' 或 \" \"）括起来",
    "提示3：试试写 print('Hello') 然后点运行"
  ]
};

// 前端交互逻辑
let hintLevel = 0;
function showHint(lessonId) {
  const hints = HINTS[lessonId];
  if (!hints || hintLevel >= hints.length) return;
  displayHint(hints[hintLevel]);
  hintLevel++;
}
```

## 单选 vs 多选判断逻辑

```javascript
function checkAnswer(selected, correct) {
  // 选择题：只比较第一个字符
  // 选项格式："A. xxx"、"B. xxx"
  if (selected.trim().charAt(0) === correct) {
    return { correct: true, message: "✓ 正确！" };
  } else {
    return { correct: false, message: "✗ 不对哦，再想想" };
  }
}
```

## 错误友好翻译映射表

```javascript
const ERROR_TRANSLATIONS = [
  {
    pattern: /NameError.*is not defined/,
    friendly: (match) => {
      const varName = match[0].match(/'([^']+)'/)?.[1] || '变量';
      return `"${varName}" 还没有定义。可能是拼写错了？或者忘记给这个变量赋值了？`;
    }
  },
  {
    pattern: /SyntaxError.*invalid syntax/,
    friendly: (match) => {
      const lineMatch = match[0].match(/line (\d+)/);
      const line = lineMatch ? lineMatch[1] : '某';
      return `第 ${line} 行有语法错误。检查一下：是否漏了冒号 : ？括号是否配对？引号是否成对？`;
    }
  },
  {
    pattern: /IndentationError/,
    friendly: "代码缩进有问题。Python 要求同一层的代码缩进对齐，检查是否混用了 Tab 和空格。"
  },
  {
    pattern: /TypeError.*not subscriptable/,
    friendly: "这个变量是空的（None），不能使用 [] 取值。检查一下前面的函数是否返回了值？"
  },
  {
    pattern: /IndexError.*index out of range/,
    friendly: "列表下标越界了！如果列表有 N 个元素，下标范围是 0 ~ N-1。"
  },
  {
    pattern: /ZeroDivisionError/,
    friendly: "除数不能为 0！检查一下是不是忘记了分母不能为 0。"
  },
  {
    pattern: /TypeError.*cannot.*int/,
    friendly: "类型错误。是不是把字符串当数字用了？需要用 int() 或 float() 转换。"
  },
  {
    pattern: /ModuleNotFoundError/,
    friendly: "这个模块在浏览器环境中不可用。可以查看课程材料了解它的用法。"
  },
  {
    pattern: /ValueError/,
    friendly: "值错误。传入的参数类型正确，但值不符合要求。检查一下输入的值是否有效。"
  }
];

function getFriendlyError(errorMessage) {
  for (const { pattern, friendly } of ERROR_TRANSLATIONS) {
    const match = errorMessage.match(pattern);
    if (match) {
      return typeof friendly === 'function' ? friendly(match) : friendly;
    }
  }
  return `程序运行出错：${errorMessage}`;
}
```
