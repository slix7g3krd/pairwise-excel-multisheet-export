# pairwise-excel-multisheet-export

## 领域

应用开发

## 主题

Excel 多工作表导出

## 说明

分表按维度、表名按截断、金额按数值。

## 目录

- `fullstack/__init__.py`
- `fullstack/xlsheet.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_xlsheet.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
