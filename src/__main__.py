from src.arguments_parser import args_parser


def main() -> None:
    """ point d'entree du programme """
    args = args_parser()

    print(args)


if __name__ == "__main__":
    main()
