def main():
    best_error = None

    for q in range(2, 16):
        for n in range(50, 433):
            ratio = n / q
            fs = ratio * 1000000 / 256
            error = abs(fs - 44100)
            if best_error is None or error < best_error:
                best_error = error
                print(f'q: {q}  |  n: {n}  |  fs: {fs}  | error: {error}  | % err: {error / 44100 * 100}')
        print(f'q = {q}')


if __name__ == '__main__':
    main()
