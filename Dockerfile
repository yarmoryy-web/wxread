FROM python:3.10-slim

# 设置工作目录
WORKDIR /app

# 设置时区为中国时区
ENV TZ=Asia/Shanghai
RUN ln -snf /usr/share/zoneinfo/$TZ /etc/localtime && echo $TZ > /etc/timezone

ENV PATH="/usr/local/bin:${PATH}"

# 复制项目文件
COPY main.py push.py config.py log_utils.py scheduler.py ./

# 安装 Python 依赖（scheduler.py 需要 apscheduler 与 tzdata）
RUN python -m pip install --no-cache-dir \
    'requests>=2.32.3' \
    'urllib3>=2.2.3' \
    'apscheduler>=3.10' \
    'tzdata'

# 定时调度由 scheduler.py（APScheduler）负责，默认每天凌晨1点执行
# 可通过环境变量 CRON_SCHEDULE 调整（标准 cron 五字段格式）
ENV CRON_SCHEDULE="0 1 * * *"

# 启动命令
CMD ["python", "scheduler.py"]
