
"""
# views.py
import base64
import requests
from django.http import JsonResponse


def generate_mpesa_access_token(request):
    
    # Request a Daraja access token using Basic Auth credentials.
    
    consumer_key = "eSQFZduKSQDj680euPXR4huvjcpfYJkWsbAK6T4dOAVsTNA8"
    consumer_secret = "pBPwGPOxtmB9fvu8vhc1Y4slVZAuG5ROgKPys9GrhKLcw9iGGcs77xpFJYLRM3nM"

    # Combine and encode the key:secret pair
    auth_string = f"{consumer_key}:{consumer_secret}"
    encoded_auth = base64.b64encode(auth_string.encode()).decode()

    # Build the header
    headers = {
        "Authorization": f"Basic {encoded_auth}"
    }

    # The Daraja OAuth endpoint
    api_url = "https://sandbox.safaricom.co.ke/oauth/v1/generate"

    # Add query parameters
    params = {
        "grant_type": "client_credentials"
    }

    try:
        response = requests.get(api_url, headers=headers, params=params)
        response.raise_for_status()

        data = response.json()
        print(data)
        return JsonResponse({
            "access_token": data.get("access_token"),
            "expires_in": data.get("expires_in"),
            "status": "success"
        })

    except requests.exceptions.RequestException as e:
        return JsonResponse({"error": str(e)}, status=400)
        
        
"""

import base64
import requests
from django.http import JsonResponse
from django.utils import timezone
from datetime import datetime
import os

def stk_push(request):
    """
    Initiate an STK Push (Lipa Na M-Pesa Online Payment)
    """

    # ----------------------------
    # 1️⃣ M-Pesa Configuration
    # ----------------------------
    business_shortcode = "174379"  # Use the sandbox shortcode from Daraja portal
    lipa_na_mpesa_passkey = "bfb279f9aa9bdbcf158e97dd71a467cd2e0c893059b10f78e6b72ada1ed2c919"

    # The phone number to receive the STK push
    phone_number = "254722755447"  # Must be in format 2547XXXXXXXX

    # The amount to charge
    amount = 1  # Use 1 shilling for sandbox testing

    # Your callback URL (M-Pesa will send response here)
    callback_url = "https://carmelia-hyperscholastic-uneugenically.ngrok-free.dev/mpesa/callback/"  # use ngrok for local testing

    # Account reference and description
    account_reference = "Test123"
    transaction_desc = "Payment for testing"

    # ----------------------------
    # 2️⃣ Generate Timestamp
    # ----------------------------
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")

    # ----------------------------
    # 3️⃣ Generate Password
    # ----------------------------
    # Password = base64_encode(Shortcode + Passkey + Timestamp)
    data_to_encode = business_shortcode + lipa_na_mpesa_passkey + timestamp
    password = base64.b64encode(data_to_encode.encode()).decode('utf-8')

    # ----------------------------
    # 4️⃣ Get Access Token
    # ----------------------------
    consumer_key = "eSQFZduKSQDj680euPXR4huvjcpfYJkWsbAK6T4dOAVsTNA8"
    consumer_secret = "pBPwGPOxtmB9fvu8vhc1Y4slVZAuG5ROgKPys9GrhKLcw9iGGcs77xpFJYLRM3nM"

    # Encode consumer key:secret
    auth_string = f"{consumer_key}:{consumer_secret}"
    encoded_auth = base64.b64encode(auth_string.encode()).decode()

    # Request access token
    token_url = "https://sandbox.safaricom.co.ke/oauth/v1/generate?grant_type=client_credentials"
    token_headers = {"Authorization": f"Basic {encoded_auth}"}
    token_response = requests.get(token_url, headers=token_headers)
    access_token = token_response.json().get("access_token")

    # ----------------------------
    # 5️⃣ Build STK Push Request
    # ----------------------------
    api_url = "https://sandbox.safaricom.co.ke/mpesa/stkpush/v1/processrequest"
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json"
    }

    payload = {
        "BusinessShortCode": business_shortcode,
        "Password": password,
        "Timestamp": timestamp,
        "TransactionType": "CustomerPayBillOnline",
        "Amount": amount,
        "PartyA": phone_number,
        "PartyB": business_shortcode,
        "PhoneNumber": phone_number,
        "CallBackURL": callback_url,
        "AccountReference": account_reference,
        "TransactionDesc": transaction_desc
    }

    # ----------------------------
    # 6️⃣ Send STK Push Request
    # ----------------------------
    response = requests.post(api_url, json=payload, headers=headers)
    data = response.json()

    # ----------------------------
    # 7️⃣ Return Response
    # ----------------------------
    return JsonResponse(data)

