# Odd-Even Classifier

> **WARNING: Safety First**
> 
> Read before running!
> 1. **Enter integers only:** Decimals like `2.4` will be forced into the **odd (`od`)** list.
> 2. **No strings allowed:** Using quotes like `"10"` or `"apple"` will immediately crash the program (`TypeError`).
> 3. **Beware of the 9-quadrillion limit:** Numbers greater than or equal to `9007199254740993` lose floating-point precision, turning **odd numbers into even numbers**.

### Features
* **Ultra-Lightweight Architecture:** Pure Python in **just 14 lines**, rivaling the legendary `left-pad` (11 lines). Zero external dependencies required.
* **Full Support for Zero and Negative Numbers:** Classifies not only positive integers, but also `0` (even) and negative integers like `-3` (odd) without hesitation.
* **Bilingual Comments Included:** Supports both Korean and English comments out of the box, including the developer's signature `야르` comment.
* **Intuitive Variable Names:** Minimizes typing fatigue with minimalist naming: `En` for even and `od` for odd.

### Usage
1. Open the Python file.
2. Locate `number = 9` and change it to any integer you want.
3. Run the script and see whether it lands in `En` (even) or `od` (odd).

---

# 홀짝 판별기

> **경고: 안전 제일**
> 
> 코드를 실행하기 전에 아래 사항을 반드시 숙지하세요.
> 1. **오직 정수(Integer)만 입력하세요:** `2.4` 같은 소수점을 넣으면 강제로 **홀수(`od`)** 취급당합니다.
> 2. **글자(String) 입력 절대 금지:** `"10"`이나 `"사과"`처럼 따옴표를 붙이면 프로그램이 즉시 폭발(`TypeError`)합니다.
> 3. **9천조 한계치 주의:** `9007199254740993` 이상의 거대한 숫자를 넣으면 컴퓨터가 소수점을 까먹어서 **홀수가 짝수로 변하는 기적**이 일어납니다.

### 이 프로젝트의 자랑거리
* **압도적인 초경량 아키텍처:** 전 세계를 흔들었던 `left-pad`(11줄)에 필적하는 **단 14줄**의 순수 파이썬 코드입니다. 외부 라이브러리 설치가 전혀 필요 없습니다.
* **음수 및 0 완벽 지원:** 양수뿐만 아니라 `0`(짝수)과 `-3`(홀수) 같은 음의 정수까지 거침없이 분류합니다.
* **글로벌 다국어 주석 탑재:** 한국어와 영어를 동시에 지원하며, 개발자의 영혼이 담긴 `야르` 주석이 기본 포함되어 있습니다.
* **직관적인 변수명:** 짝수는 `En`, 홀수는 `od`라는 미니멀한 네이밍으로 타이핑 피로도를 최소화했습니다.

### 사용법
1. 파이썬 파일을 엽니다.
2. `number = 9` 부분을 찾아 원하는 정수로 수정합니다.
3. 실행하고 `En`(짝수)과 `od`(홀수) 중 어디에 들어갔는지 확인합니다.