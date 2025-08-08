import streamlit as st

st.title("BMI Calculator")

weight= st.text_input("Enter your weight")
height= st.text_input("Enter your height")


if st.button("Calculate"):
	bmi=int(weight) / (float(height)**2)
	if bmi<16.0:
		st.success("You are severely underweight")
	elif bmi >= 16.0 and bmi <= 16.9:
		st.success("You are very underweight")
	elif bmi >= 17.0 and bmi <= 18.4:
		st.suucess("You are underweight")
	elif bmi >= 18.5 and bmi <= 24.9:
		st.success("You are Normal (healthy weight)")
	elif bmi >= 25.0 and bmi <= 29.9:
		st.success("You are overweight")
	elif bmi >= 30.0 and bmi <= 34.9:
		st.success("You are obese class I (moderate)")
	elif bmi >= 35.0 and bmi <= 39.9:
		st.success("You are obese class II (severe)")
	else:
		st.success("You are obese class III (very severe/morbid obesity)")

