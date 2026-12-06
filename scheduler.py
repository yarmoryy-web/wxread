import os
import sys
import time
import logging
import subprocess
from datetime import datetime, timedelta

# 配置日志输出到标准输出
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[logging.StreamHandler(sys.stdout)]
)

# 每轮阅读次数：每次请求计 30 秒，120 次 = 60 分钟
READ_NUM = int(os.getenv("READ_NUM") or 120)
# 每轮读完后的休息分钟数
REST_MINUTES = int(os.getenv("REST_MINUTES") or 20)

def run_job():
    logging.info(f"开始执行阅读任务（本轮 {READ_NUM} 次，约 {READ_NUM * 0.5:.0f} 分钟）...")
    env = dict(os.environ)
    env["READ_NUM"] = str(READ_NUM)
    try:
        # 以子进程运行 main.py，以保持运行环境的独立和纯净
        subprocess.run(
            [sys.executable, "main.py"],
            capture_output=False,
            check=True,
            env=env,
        )
        logging.info("本轮阅读任务执行成功。")
        return True
    except subprocess.CalledProcessError as e:
        logging.error(f"本轮阅读任务执行失败，退出码：{e.returncode}")
        return False
    except Exception as e:
        logging.error(f"运行任务时发生异常: {e}")
        return False

if __name__ == "__main__":
    logging.info(f"循环阅读模式：每轮读 {READ_NUM * 0.5:.0f} 分钟，休息 {REST_MINUTES} 分钟后继续。")
    cycle = 0
    while True:
        cycle += 1
        logging.info(f"===== 第 {cycle} 轮 =====")
        run_job()
        next_time = datetime.now() + timedelta(minutes=REST_MINUTES)
        logging.info(f"休息 {REST_MINUTES} 分钟，下一轮预计 {next_time.strftime('%Y-%m-%d %H:%M:%S')} 开始。")
        time.sleep(REST_MINUTES * 60)
