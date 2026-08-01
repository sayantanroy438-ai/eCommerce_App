import streamlit as st

st.title("🛒 E-Commerce Order Summary")

# 1. INPUT SECTION
# Take inputs from the user
item_name = st.text_input("Enter Item Name")
quantity = st.number_input("Enter Quantity", min_value=1, step=1)
price_per_unit = st.number_input("Enter Price per Unit ($)", min_value=0.0, step=0.01)

# Optional inputs
coupon_code = st.text_input("Enter Coupon Code", placeholder="SAVE10 or WELCOME20")
tax_rate = st.slider("Select Tax Rate (%)", min_value=0, max_value=20, value=8)

# Button to start calculation
if st.button("Calculate"):
    
    # 2. CALCULATIONS
    # Step 1: Calculate total cost
    total_cost = quantity * price_per_unit
    
    # Step 2: Apply 5% discount if total cost is more than $100
    discount = 0
    if total_cost > 100:
        discount = total_cost * 0.05
    
    # Step 3: Cost after applying first discount
    cost_after_discount = total_cost - discount
    
    # Step 4: Apply extra coupon discount
    coupon_discount = 0
    if coupon_code.upper() == "SAVE10":
        coupon_discount = cost_after_discount * 0.10  # 10% extra off
        cost_after_discount -= coupon_discount
    elif coupon_code.upper() == "WELCOME20":
        coupon_discount = cost_after_discount * 0.20  # 20% extra off
        cost_after_discount -= coupon_discount
    
    # Step 5: Add tax based on selected tax rate
    tax = cost_after_discount * (tax_rate / 100)
    
    # Step 6: Calculate final payable amount
    final_amount = cost_after_discount + tax
    
    # 3. DISPLAY RESULTS
    st.subheader("📄 Order Summary")
    st.write("**Item:**", item_name)
    st.write("**Quantity:**", quantity)
    st.write("**Price per Unit:** $", round(price_per_unit, 2))
    st.write("**Total Cost:** $", round(total_cost, 2))
    st.write("**Discount 5%:** $", round(discount, 2))
    
    # Show coupon discount only if applied
    if coupon_discount > 0:
        st.write("**Coupon Discount:** $", round(coupon_discount, 2))
    
    st.write("**Tax (", tax_rate, "%):** $", round(tax, 2))
    st.success("**Final Payable Amount:** $ " + str(round(final_amount, 2)))
    
    # 4. EXTRA MESSAGES
    # Show message if no 5% discount applied
    if total_cost <= 100:
        st.info("Note: 5% discount applies only if total cost is more than $100")
    
    # Show warning if coupon code is wrong
    if coupon_discount == 0 and coupon_code != "":
        st.warning("Invalid coupon code. Try: SAVE10 or WELCOME20")