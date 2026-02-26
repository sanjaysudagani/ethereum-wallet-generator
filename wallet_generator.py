#!/usr/bin/env python3
"""Generate Ethereum wallets with 24-word seed phrases and export to .xlsx."""

from __future__ import annotations

import argparse
import os
from datetime import datetime, timezone

import xlsxwriter
from eth_account import Account

MAX_WALLETS = 1_000_000
PROGRESS_INTERVAL = 1_000


def parse_wallet_count(value: str) -> int:
    normalized = str(value).replace(",", "").strip()
    try:
        count = int(normalized)
    except ValueError as exc:
        raise ValueError("Enter a positive whole number like 10, 100, 1000.") from exc

    if count <= 0:
        raise ValueError("Enter a positive whole number like 10, 100, 1000.")
    if count > MAX_WALLETS:
        raise ValueError(f"Enter {MAX_WALLETS:,} or less.")
    return count


def ask_wallet_count() -> int:
    while True:
        answer = input("How many Ethereum wallets do you need? (e.g. 10, 100, 1000, 100000): ")
        try:
            return parse_wallet_count(answer)
        except ValueError as err:
            print(f"Invalid input: {err}\n")


def default_output_name() -> str:
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
    return f"ethereum-wallets-{stamp}.xlsx"


def resolve_output_path(path_value: str | None) -> str:
    if not path_value:
        return os.path.abspath(default_output_name())

    path_value = path_value.strip()
    if not path_value:
        raise ValueError("Output path cannot be empty.")
    if not path_value.lower().endswith(".xlsx"):
        raise ValueError("Output file must end with .xlsx")
    return os.path.abspath(path_value)


def ensure_output_dir_exists(output_path: str) -> None:
    folder = os.path.dirname(output_path)
    if folder:
        os.makedirs(folder, exist_ok=True)


def generate_wallet_row(index: int) -> list[object]:
    account, mnemonic = Account.create_with_mnemonic(num_words=24)
    key_hex = account.key.hex()
    if not key_hex.startswith("0x"):
        key_hex = "0x" + key_hex

    return [
        index,
        account.address,
        key_hex,
        mnemonic,
    ]


def write_xlsx(wallet_count: int, output_path: str) -> None:
    workbook = xlsxwriter.Workbook(output_path, {"constant_memory": True})
    worksheet = workbook.add_worksheet("Ethereum Wallets")

    header_fmt = workbook.add_format(
        {
            "bold": True,
            "font_color": "#FFFFFF",
            "bg_color": "#1F4E78",
            "align": "center",
            "valign": "vcenter",
            "border": 1,
        }
    )
    center_fmt = workbook.add_format({"align": "center", "valign": "vcenter", "border": 1})
    left_fmt = workbook.add_format({"align": "left", "valign": "vcenter", "border": 1})
    wrap_left_fmt = workbook.add_format(
        {"align": "left", "valign": "vcenter", "text_wrap": True, "border": 1}
    )

    worksheet.set_default_row(20)
    worksheet.set_row(0, 24)
    worksheet.freeze_panes(1, 0)
    worksheet.autofilter(0, 0, 0, 3)
    worksheet.set_column("A:A", 8)
    worksheet.set_column("B:B", 46)
    worksheet.set_column("C:C", 68)
    worksheet.set_column("D:D", 120)

    headers = [
        "No",
        "Ethereum Address",
        "Private Key",
        "Seed Phrase (24 words)",
    ]
    for col, value in enumerate(headers):
        worksheet.write(0, col, value, header_fmt)

    for i in range(1, wallet_count + 1):
        row = generate_wallet_row(i)
        excel_row = i
        worksheet.write(excel_row, 0, row[0], center_fmt)
        worksheet.write(excel_row, 1, row[1], left_fmt)
        worksheet.write(excel_row, 2, row[2], left_fmt)
        worksheet.write(excel_row, 3, row[3], wrap_left_fmt)

        if i % PROGRESS_INTERVAL == 0 or i == wallet_count:
            print(f"Generated {i:,} / {wallet_count:,} wallets...")

    workbook.close()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate Ethereum wallets with 24-word seed phrases and export to .xlsx"
    )
    parser.add_argument("-c", "--count", help="Number of wallets to generate")
    parser.add_argument("-o", "--output", help="Output .xlsx path")
    return parser.parse_args()


def main() -> None:
    Account.enable_unaudited_hdwallet_features()
    args = parse_args()

    print("Ethereum Wallet Generator (24-word seed phrase)")
    print("------------------------------------------------")

    count = parse_wallet_count(args.count) if args.count is not None else ask_wallet_count()
    output_path = resolve_output_path(args.output)
    ensure_output_dir_exists(output_path)

    print(f"\nGenerating {count:,} wallet(s)...")
    print(f"Output file: {output_path}\n")

    write_xlsx(count, output_path)

    print("\nDone.")
    print(f"Excel file created at: {output_path}")
    print("Keep this file private. It contains private keys and seed phrases.")


if __name__ == "__main__":
    main()
