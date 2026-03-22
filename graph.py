import streamlit as st
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd



#list variable
x_axis = [] # days
x_axis_num = []
x_axis_ext_arr =[]
y_projected_arr =[]
y_axis = []  # delays in minutes y_axis = [2,3,4,5,-12,21]
y_axis_dev =[] #deviation from mean
y_axis_ideal= [] #deviation from ideal zero
y_axis_zero = [] #zero line 
y_axis_mean_arr =[]

st.warning("Step 1. update database it will tell you one time performance ")
st.warning("Step2 click on fetch you will get the whole performance")
st.warning("Step 3 analyse both")

# input + data handling

delays = st.text_input("enter the delays")

if len(y_axis) == 0 :
    if st.button("fetch previous data \ total data"):
        with open("data.txt","r") as g:
         str_dat = g.readline().split(",")
         int_lst = []
         for i in range(len(str_dat)):
             int_lst.append(int(str_dat[i]))
         y_axis = int_lst             

if st.button("update database\one time data"):
        delay_lst = delays.split(",")
        num_delay_lst = []
        for i in range (len(delay_lst)):
            num_delay_lst.append(int(delay_lst[i].strip()))

        if "count" not in st.session_state: 
            st.session_state['count'] =0
        st.session_state.count += 1

        st.write(st.session_state.count)
        if "key" not in st.session_state:
            st.session_state.key = y_axis
        st.session_state.key += num_delay_lst
        st.write(st.session_state.key)

        y_axis = st.session_state.key

        
        with open("data.txt","a") as f:
            for i in range(len(y_axis) - 1):
                f.writelines(str(y_axis[i]) + ",")
            f.writelines(str(y_axis[len(y_axis)-1]))

# printed x_axis
for day in range (1,len(y_axis)+1):
    x_axis.append(f"task {day}")

# printed x_axis numerical
for day in range (1,len(y_axis)+1):
    x_axis_num.append(day)

# printed x_axis mean
x_mean = np.mean(x_axis_num)

#printed variance of x
x_axis_var = np.var(x_axis_num)

#x_axis extended
for day_pred in range (1,len(y_axis)+90):
    if day_pred<= len(y_axis):
        x_axis_ext_arr.append(x_axis_num[day_pred-1])
    else:
        x_axis_ext_arr.append(day_pred)



# printed y_axis mean
arr = np.array(y_axis)
y_axis_mean = np.mean(arr)

#printed Y_mean _array
for i in range(0,len(y_axis)):
    y_axis_mean_arr.append(float(y_axis_mean))

# printed y_axis deviation
for i in range (0,len(y_axis)):
    y_axis_dev.append(float(y_axis[i]-y_axis_mean))


#printed Y_axis deviation from zero
for i in range (0,len(y_axis)):
    if y_axis[i]<0:
        y_axis_ideal.append(0)
    
    else:
        y_axis_ideal.append(y_axis[i])

#printed y=0 line
for i in range(0,len(y_axis)):
    y_axis_zero.append(0)


#printed variance of Y_axis from mean 
Y_mean_line_var = np.var(y_axis_dev)
st.write(f"The Variance from mean line is {Y_mean_line_var}")

#regressed line
reg_coff = np.cov(x_axis_num,y_axis,ddof=0)[0,1]/x_axis_var
reg_intercept = y_axis_mean -reg_coff*x_mean

for i in range(1,len(x_axis_ext_arr)+1):
    reg_equation = reg_intercept +((reg_coff)*x_axis_ext_arr[i-1])
    y_projected_arr.append(float(reg_equation))


#plotting the graph
figr,axisr=plt.subplots()
axisr.plot(x_axis,y_axis_zero,label ='zero min delay', linestyle=':')
axisr.plot(x_axis,y_axis_dev,label ='deviation from mean line')
axisr.plot(x_axis,y_axis_mean_arr,label ='mean line',linestyle=':')
axisr.legend()
#regressed plotting 
figre,axisre = plt.subplots()
axisre.plot(x_axis_ext_arr,y_projected_arr,label='regressed line',linestyle='--')
axisre.legend()

# data table
df = pd.DataFrame({
    'no_of_days' : x_axis,
    'delays' : y_axis
})
st.dataframe(df)



#subplotting the sub_graphs
fig,axis=plt.subplots(2,1)

axis[0].plot(x_axis,y_axis,label ='delay line')
axis[0].legend()
axis[1].plot(x_axis,y_axis_ideal,label = 'delay in positive')
axis[1].legend()

#final coefficients



st.write(reg_coff)
if reg_coff<0:
    st.info("delays reducing continue the routine")
else :
    st.info("delays are increasing needed to change the routine ")



st.write("average total delay per task:",y_axis_mean)

#consistency parameter
st.info(Y_mean_line_var)
if Y_mean_line_var > 20:
    st.warning("Highly inconsistent performance ⚠️")
elif Y_mean_line_var > 5:
    st.info("Moderately consistent performance")
else:
    st.success("Very consistent performance ✅")

#max delay
max_delay = max(y_axis)

st.write(f"Maximum delay observed: {max_delay}")

if max_delay > 20:
    st.error("Extreme delay detected 🚨")
elif max_delay > 10:
    st.warning("High delay spikes present ⚠️")
    
# recent performance

recent_avg = np.mean(y_axis[-24:])  # last 24 entries 6 days

st.write(f"Recent average delay (last 24): {recent_avg:.2f} minutes")

if recent_avg > y_axis_mean:
    st.warning("Recent performance is worse than overall ⚠️")
else:
    st.success("Recent performance is improving ✅")
   
st.pyplot(figre)
st.pyplot(figr)
st.pyplot(fig)




         



