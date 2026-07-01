# Test script to verify all installations

print("Testing imports...")
print("-" * 50)

try:
    import pandas as pd
    print("✓ pandas imported successfully")
except ImportError as e:
    print(f"✗ pandas failed: {e}")

try:
    import numpy as np
    print("✓ numpy imported successfully")
except ImportError as e:
    print(f"✗ numpy failed: {e}")

try:
    import xgboost as xgb
    print("✓ xgboost imported successfully")
except ImportError as e:
    print(f"✗ xgboost failed: {e}")

try:
    from web3 import Web3
    print("✓ web3 imported successfully")
except ImportError as e:
    print(f"✗ web3 failed: {e}")

try:
    import flask
    print("✓ flask imported successfully")
except ImportError as e:
    print(f"✗ flask failed: {e}")

print("-" * 50)
print("\nTesting Web3 connection to Ganache...")

try:
    from web3 import Web3
    w3 = Web3(Web3.HTTPProvider('http://127.0.0.1:7545'))
    
    if w3.is_connected():
        print("✓ Successfully connected to Ganache!")
        print(f"  Connected to network: Chain ID {w3.eth.chain_id}")
        accounts = w3.eth.accounts
        print(f"  Found {len(accounts)} accounts")
        print(f"  First account: {accounts[0]}")
    else:
        print("✗ Could not connect to Ganache")
        print("  Make sure Ganache is running on port 7545")
except Exception as e:
    print(f"✗ Connection failed: {e}")
    print("  Make sure Ganache is running!")

print("-" * 50)
print("\nAll tests completed!")
