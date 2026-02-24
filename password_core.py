import secrets
import string


def password_generator(length : int, is_uppercase : bool = True, is_lowercase : bool = True,
        is_digit : bool = True, is_symbol : bool = True, must_include_selected : bool = True) -> str:

    if length < 4:
        raise ValueError("Password length must be at least 4")

    pools = []

    if is_uppercase:
        pools.append(string.ascii_uppercase)

    if is_lowercase:
        pools.append(string.ascii_lowercase)

    if is_digit:
        pools.append(string.digits)

    if is_symbol:
        pools.append("!@#$%^&*()-_=+[]{};:,.?/")

    if not pools:
        raise ValueError("Password must contain at least one character")

    if must_include_selected and length < len(pools) :
        raise ValueError(f"length must be at least {len(pools)} characters")

    all_chars = "".join(pools)

    password_chars = []
    if must_include_selected :
        for pool in pools :
            password_chars.append(secrets.choice(pool))
    remaining = length - len(password_chars)
    for _ in range(remaining):
        password_chars.append(secrets.choice(all_chars))

    secrets.SystemRandom().shuffle(password_chars)
    return "".join(password_chars)