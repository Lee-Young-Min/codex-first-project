# Codex First Project

간단한 Python CLI 인사 도구입니다. `argparse`를 사용해 이름과 인사말을 받아 출력합니다.

## 사용법

```sh
python3 src/hello.py --name Youngmin
python3 src/hello.py --name Youngmin --greeting Hello
python3 src/hello.py
```

옵션:
- `--name`: 인사할 사용자 이름
- `--greeting`: 사용할 인사말, 기본값은 `안녕하세요`

`--name`을 지정하지 않으면 실행 중 `상대방의 이름을 입력하세요:`라는 메시지로 이름을 입력받습니다. 빈 값을 넣으면 다시 입력을 요청합니다.
