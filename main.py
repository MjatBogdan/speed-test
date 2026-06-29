import requests
import argparse
from time import time
from collections import namedtuple
import logging


logger = logging.getLogger()
logger.setLevel(logging.DEBUG)
fh = logging.FileHandler('.log')
fh.setFormatter(logging.Formatter('%(asctime)s | %(levelname)s | %(message)s'))
logger.addHandler(fh)


DEFAULT_URL = 'https://github.com/MjatBogdan/speed-test/blob/main/static/test_data'


RequestMeasure = namedtuple('RequestMeasure', ['time', 'content_size'])


def measure_internet_speed(url: str) -> float:
    measures: list[RequestMeasure] = []
    for _ in range(10):
        start = time()
        resp = requests.get(url)
        end = time()
        measures.append(RequestMeasure(end-start, len(resp.content)))
    return sum(r.content_size for r in measures) / sum(r.time for r in measures)


def to_mb_per_sec(bytes_per_second):
    return bytes_per_second / 1024 / 1024


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--url', '-o', type=str, default=DEFAULT_URL, help='url for speed test')
    args = parser.parse_args()

    speed = measure_internet_speed(args.url)
    print(f'Internet speed {to_mb_per_sec(speed)} mb/sec')
