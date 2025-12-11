# TaskRunner

一个简单的任务运行器库，提供任务定义、调度和执行功能。

## Features

- **Task 任务类** - 封装可执行任务
- **TaskRunner 运行器** - 管理和执行任务
- **Scheduler 调度器** - 支持定时和周期任务
- **工具函数** - retry 重试装饰器、timeout 超时装饰器

## Project Structure

```
TaskRunner/
├── taskrunner/          # 主代码包
│   ├── __init__.py      # 包入口
│   ├── core.py          # 核心功能
│   ├── scheduler.py     # 调度器
│   └── utils.py         # 工具函数
├── tests/               # 测试目录
│   ├── test_core.py
│   ├── test_scheduler.py
│   └── test_utils.py
├── examples/            # 示例代码
│   └── basic_usage.py
├── README.md
├── setup.py
└── requirements.txt
```

## Installation

```bash
git clone https://github.com/mcpmark-test-xjtu/TaskRunner.git
cd TaskRunner
pip install -e .
```

## Usage

### 基本用法

```python
from taskrunner import TaskRunner

runner = TaskRunner()
runner.add_task("greet", lambda: "Hello, World!")
results = runner.run_all()
print(results)  # {'greet': 'Hello, World!'}
```

### 使用调度器

```python
from taskrunner import Scheduler, ScheduleType

scheduler = Scheduler()
scheduler.schedule("cleanup", cleanup_func, ScheduleType.DAILY)
```

### 使用装饰器

```python
from taskrunner import retry, timeout

@retry(max_attempts=3)
def unstable_operation():
    pass

@timeout(seconds=5.0)
def long_running_task():
    pass
```

## API Reference

### Task
- `name`: 任务名称
- `func`: 执行函数
- `run()`: 执行任务

### TaskRunner
- `add_task(name, func, *args, **kwargs)`: 添加任务
- `run_all()`: 执行所有任务
- `get_task(name)`: 获取任务

### Scheduler
- `schedule(name, func, schedule_type)`: 调度任务
- `unschedule(name)`: 取消调度
- `get_pending()`: 获取待执行任务

## Contributing

欢迎贡献！请查看 [CONTRIBUTING.md](CONTRIBUTING.md) 了解详情。

## License

MIT License - 详见 [LICENSE](LICENSE) 文件

