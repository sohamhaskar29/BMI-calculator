import streamlit as st

st.title("BMI CAlCULATOR")

st.write("Enter Your Details Below")

weight=st.number_input("Weight(Kg)",min_value=1)

height=st.number_input("Height(m)",min_value=0.1)

if st.button("Calculate BMI"):
    bmi=weight/(height**2)

    st.write(f"Your BMI is : **{bmi:.2f}**")

    if bmi < 18.5:
        st.warning("Category : Underweight")

    elif bmi< 25:
        st.success("Category : Healthy Weight")

    elif bmi< 30:
        st.warning("Category : Overweight")

    else:
        st.error("Category : Obese")


st.divider()
st.caption("Made by Soham using Python + streamlit. Thank You")