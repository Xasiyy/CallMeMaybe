import argparse


def args_parser() -> argparse.Namespace:
    """
        recuperer les arguments -- et leurs donner un path par defaut
        ou un path personnaliser
    """
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--input",
        default="./data/input/function_calling_tests.json",
        help=(
            "Path to the JSON file containing the prompts to process "
            "(default: %(default)s)"
        ),
    )
    parser.add_argument(
        "--output",
        default="./data/output/function_calling_results.json",
        help="Path where the results will be written (default: %(default)s)",
    )
    parser.add_argument(
        "--functions_definition",
        default="./data/input/functions_definition.json",
        help=(
            "Path to the JSON file containing the functions definition "
            "(default: %(default)s)"
        ),
    )
    args = parser.parse_args()

    return args
