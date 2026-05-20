'''
Creat by :Ahlam al Jumaa
Date : 5 March 2004
Supervised by :Dr .Youns Gamal Elddin
'''
def calculate_grad(mark):
    grad =''
    if mark >=81:
        grad='Excellent'
    elif mark >=71:
       grad='very good'
    elif mark >=61:
      grad='Good'
    elif mark >=51:
      grad='weak'
    elif mark ==50:
      grad='pass'
    else:
      grad='fail'
    return grad

# 
  
student_name ='Ahlam al Jumaa'
student_id='2026111333'
print('Name :' ,student_name)
print('Id :' ,student_id)
print('\nGreads:')
print('python programme 101 :',calculate_grad(87))
print('Math :',calculate_grad(81))
print('Pysical:',calculate_grad(71))
print('English :',calculate_grad(87))