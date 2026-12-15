"""Run the Deutsch algorithm from the command line."""

import argparse

from deutsch import ORACLES, plot_results, run_deutsch


def positive_int(value):
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError("must be at least 1")
    return number


def parse_args():
    parser = argparse.ArgumentParser(description="Deutsch algorithm simulation")
    parser.add_argument("--oracle", type=int, choices=sorted(ORACLES),
                        help="oracle to run (default: all four)")
    parser.add_argument("--shots", type=positive_int, default=100,
                        help="number of shots per oracle (default: 100)")
    parser.add_argument("--aer", action="store_true",
                        help="also run on Qiskit's Aer simulator")
    parser.add_argument("--plot", action="store_true",
                        help="show a histogram of our simulator's results")
    return parser.parse_args()


def main():
    args = parse_args()
    if args.aer:
        # Imported here so that Qiskit is only needed with --aer
        from deutsch_aer import deutsch_algorithm_aer

    selected = [args.oracle] if args.oracle else sorted(ORACLES)
    for number in selected:
        oracle = ORACLES[number]()
        results = run_deutsch(oracle, args.shots)
        zeros, ones = results.count(0), results.count(1)
        verdict = "balanced" if ones > zeros else "constant"
        print(f"Oracle {number}: 0 -> {zeros}, 1 -> {ones} ({verdict})")

        if args.aer:
            counts, _ = deutsch_algorithm_aer(oracle, args.shots)
            print(f"     Aer: 0 -> {counts.get('0', 0)}, 1 -> {counts.get('1', 0)}")

        if args.plot:
            plot_results(results, title=f"Deutsch Algorithm: Oracle {number}")


if __name__ == "__main__":
    main()
