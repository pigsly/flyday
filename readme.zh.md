# Flyday: 智能工时调度师 
[![flyday Release](https://github.com/pigsly/flyday/actions/workflows/release.yml/badge.svg)](https://github.com/pigsly/flyday/actions/workflows/release.yml)
[![CodeQL](https://github.com/pigsly/flyday/actions/workflows/codeql.yml/badge.svg)](https://github.com/pigsly/flyday/actions/workflows/codeql.yml)

<img title="" src="flyday_small.png" alt="Flyday Logo"/> [English Version](/readme.md)

欢迎来到 **Flyday**，智能工时调度师：减压报每日工时，释放创造力！，一款灵感来自着名的数据库迁移工具 **Flyway** 的直观软件。就像 Flyway 管理和协调您的数据库迁移一样，Flyday 确保您的日常任务能够通过 CSV 文件精确且高效地进行每日工作排程。

## 目录

- [介绍](#介绍)
- [安装](#安装)
- [使用方法](#使用方法)
  - [第一步，安排本月工作。](#第一步)
  - [第二步，审查配置](#第二步)
  - [指令](#指令)
- [贡献](#贡献)
- [许可证](#许可证)

## 介绍

Flyday 从数据库迁移的概念中汲取灵感，用于精简任务分配。它优先排序任务并在时间上分佈，让您跟踪工作时数并在必要时调整日程。

核心功能：

1. 使用 CSV 文件，便于在办公软件中查看和编辑。
2. 类似 Flyway 的命令管理，易于使用。
3. 可扩展的优先级算法。

输出展示：

<img title="" src="info_sample_zh.png" alt="info_sample" width="100%">

## 安装

1. 克隆仓库：git clone <仓库地址>
2. 创建虚拟环境：
```bash
virtualenv venv
.\venv\Scripts\activate
```
3. 安装所需依赖：
```bash
pip install -r requirements.txt
```
4. 运行设置脚本（如果有）：
```bash
python setup.py install
```

## 第一步

- conf/ projects.json
您需要提供本月计划的项目，Flyday 将为您安排每天的任务。

- conf/ project_tasks.json
您可以定义项目类型，每种类型包含特定的任务。任务可以定义可用的工作时数。

## 第二步

在 conf/config.json 中:

- priority_method: 提供两种优先级算法。第一种是 LongestJobFirst，工时较长的项目具有更高的优先级。第二种是 AlternatingApproach，交替处理工时长短不一的项目集，以生成每日任务。这确保短期任务不会被过度延迟，适用于有突发休假或缺席的月份。默认设置为 AlternatingApproach。

- maxhours: 一天中的工作时数，以正数表示，可支援半小时（例如 `3.5`）。

- alternating_flag: 为 True 或 False，用于记录目的。

## 使用方法

安装后，您可以使用提供的指令来管理您的任务。

指令

- migrate
使用此指令生成基于每日优先级的工作计划。

```bash
migrate
```

- info
提供工作计划的当前状态概览。

```bash
info
```

- repair
如发现任务计划有差异，使用此指令重新安排 projects.json 中的优先级。优先级将根据 remaining_hours 进行调整。

```bash
repair
```

- undo
如果您想回退 Schedule.csv，并备份新的 Schedule_bak.csv，使用此指令撤销上一次任务迁移。

```bash
undo
```

- leave
管理特定日期的請假時數。當您有半天或全天請假時，使用此指令記錄請假時數。系統將自動調整您的每日工作計劃，並從該日的最大工作時數中減去請假時數。

```bash
leave
```

功能特色：
- 提示輸入日期（MM/DD 格式），預設為當前日期
- 接受以 0.5 小時為單位的請假時數（例如：0.5、1、1.5、2 等）
- 將請假資料儲存在 `conf/leaves.json` 中
- 覆蓋現有請假記錄時會顯示警告
- 儲存後顯示目前請假摘要
- 為請假日生成排程時，自動添加專案編號為 P00000000 的「Special Leave」項目

記住，就像資料庫遷移一樣，一旦您與 Flyday 建立了例行公事，請養成定期使用 `info` 指令檢查您的任務計劃的習慣，並將您的任務 `migrate` 到您的 Schedule.csv。

## 许可证

根据 Apache License 分发。
