import random
from datetime import datetime, timedelta


def log_line(ip, path, status, size, timestamp, referer, agent):
    return (
        f'{ip} - - [{timestamp}] "GET {path} HTTP/1.1" '
        f'{status} {size} "{referer}" "{agent}"'
    )


pages = {
    "/dashboard": (5000, 6500),
    "/courses": (7000, 9500),
    "/results?semester=3": (3000, 4500),
}

clients = [
    ("192.0.2.10", "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"),
    ("192.0.2.21", "Mozilla/5.0 (X11; Linux x86_64)"),
]

assets = {
    "/static/site.css": 3812,
    "/static/app.js": 18460,
    "/images/logo.svg": 1230,
}

def generate_visit(page_time):
    page = random.choice(list(pages))
    min_size,max_size = pages[page]
    ip, agent = random.choice(clients)
    time_format = "%d/%b/%Y:%H:%M:%S %z"
    page_size = random.randint(min_size,max_size)

    yield log_line(ip, page, 200, page_size, page_time.strftime(time_format), "-", agent)

    referer = f"https://portal.example{page}"
    asset_time = page_time

    for asset_path, asset_size in assets.items():
        asset_time += timedelta(seconds=1)
        yield log_line(ip, asset_path, 200, asset_size, asset_time.strftime(time_format), referer, agent)

    if random.random() < 0.10:
        asset_time += timedelta(seconds=1)
        yield log_line(ip, "/favicon.ico", 404, 196, asset_time.strftime(time_format), referer, agent)

visit_start = datetime.now().astimezone()

for _ in range(3):
    for line in generate_visit(visit_start):
        print(line)
    visit_start += timedelta(seconds=10)


with open("normal.log", "w", encoding="utf-8") as log_file:
    print(line, file=log_file)