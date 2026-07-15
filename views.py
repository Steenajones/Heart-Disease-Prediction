from django.http import HttpResponse
from django.shortcuts import render, redirect
import plotly.express as px
import plotly.io as pio
import pickle
import numpy as np
import pandas as pd
from .forms import *
from django.contrib.auth import login, authenticate, logout

def index(request):
    return render(request,'index.html')

def home(request):
    return render(request,'home.html')


def register (request):
    form = UserRegisterForm()
    if request.method=='POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('log_in')
    return render(request,'register.html',{'form':form})


def log_in(request):
    error_message = None 
    if request.method == 'POST':
        name = request.POST.get("username")
        pws = request.POST.get("password")
        user = authenticate(request, username=name, password=pws)
        if user is not None:
            login(request, user)
            return redirect('/home')
        else:
            error_message = "Invalid username or password." 
    return render(request, 'log_in.html', {'error_message': error_message})



def logout_view(request):
    logout(request)
    return redirect('log_in')


def about(request):
    return render(request,'about.html')

def graph1(request):
    # Read the CSV with tab as the delimiter
    qwerty = pd.read_csv(r'C:\Project\HeartDiseasePrediction-20260422T062344Z-3-001\HeartDiseasePrediction\Source code\HeartDiseasePrediction\dataset.csv', delimiter='\t')
    
    # Check the DataFrame structure
    qwerty.tail()
    qwerty.describe()
    qwerty.select_dtypes('int')
    qwerty.select_dtypes(exclude=int)
    qwerty.describe().T
    qwerty.sample(10)
    qwerty.isnull().sum()
    qwerty.dropna(inplace=True)
    qwerty.nunique()


    fig = px.scatter(qwerty, 
                     x="age",
                     y="chol",
                     color="target",
                     title="Age vs Cholesterol with Target")
    plot_json = fig.to_json()
    return render(request, 'graph1.html', {'plot_json': plot_json})


def graph2(request):
    qwerty = pd.read_csv(r'C:\Project\HeartDiseasePrediction-20260422T062344Z-3-001\HeartDiseasePrediction\Source code\HeartDiseasePrediction\dataset.csv',delimiter='\t')
    qwerty.tail()
    qwerty.describe()
    qwerty.select_dtypes('int')
    qwerty.select_dtypes(exclude= int)
    qwerty.describe().T
    qwerty.sample(10)
    qwerty.isnull().sum()
    qwerty.dropna(inplace = True)
    qwerty.nunique()
    fig = px.bar(qwerty, 
                 x="cp",          # X-axis: Chest pain type (cp)
                 y="chol",        # Y-axis: Cholesterol level
                 color="target",  # Color by target (outcome)
                 title="Chest Pain Type vs Cholesterol by Target",
                 barmode='group', # Grouped bar mode
                 labels={"cp": "Chest Pain Type", "chol": "Cholesterol Level", "target": "Outcome"})

    plot_json = fig.to_json()
    return render(request, 'graph2.html', {'plot_json':plot_json})



def graph3(request):
    qwerty = pd.read_csv(r'C:\Project\HeartDiseasePrediction-20260422T062344Z-3-001\HeartDiseasePrediction\Source code\HeartDiseasePrediction\dataset.csv',delimiter='\t')
    qwerty.tail()
    qwerty.describe()
    qwerty.select_dtypes('int')
    qwerty.select_dtypes(exclude= int)
    qwerty.describe().T
    qwerty.sample(10)
    qwerty.isnull().sum()
    qwerty.dropna(inplace = True)
    qwerty.nunique()
    fig = px.box(qwerty, 
                 x="cp",          # X-axis: Chest pain type (cp)
                 y="chol",        # Y-axis: Cholesterol level
                 color="cp",      # Color by chest pain type
                 title="Cholesterol Levels Across Chest Pain Types",
                 labels={"cp": "Chest Pain Type", "chol": "Cholesterol Level"})

    plot_json = fig.to_json()
    return render(request, 'graph3.html', {'plot_json':plot_json})



def graph4(request):
    qwerty = pd.read_csv(r'C:\Project\HeartDiseasePrediction-20260422T062344Z-3-001\HeartDiseasePrediction\Source code\HeartDiseasePrediction\dataset.csv',delimiter='\t')
    qwerty.tail()
    qwerty.describe()
    qwerty.select_dtypes('int')
    qwerty.select_dtypes(exclude= int)
    qwerty.describe().T
    qwerty.sample(10)
    qwerty.isnull().sum()
    qwerty.dropna(inplace = True)
    qwerty.nunique()
    fig = px.histogram(qwerty, 
                       x="thalach",       # X-axis: Maximum heart rate achieved (thalach)
                       color="sex",       # Color by sex (0: Female, 1: Male)
                       title="Distribution of Maximum Heart Rate by Sex",
                       labels={"thalach": "Max Heart Rate", "sex": "Sex"},
                       nbins=20) 
    plot_json = fig.to_json()
    return render(request, 'graph4.html', {'plot_json':plot_json})



def results(request):
    if request.method == 'POST':
        
        smokerBinary = 0
        genderBinary = -1
        BPMedsBinary = -1
        PreStrokeBinary = -1
        PreHyperBinary = -1
        DiabiBinary = -1

        userGender = request.POST['gender']
        userAge = int(request.POST['age'])

        checkBox = request.POST.get('Box')
        userCigrattes = 0
        if checkBox is not None:
            userCigrattes = int(request.POST.get('Cigarettes'))
            print(type(userCigrattes))
            smokerBinary = 1
        
        userBPMed = request.POST['BPMed']
        userPreStroke = request.POST['PreStroke']
        userPreHyper = request.POST['PreHyper']
        userDiabi = request.POST['Diabi']

        userTotalCho = int(request.POST['TotalCho'])
        userSysBP = int(request.POST['SysBP'])
        userDiaBP = int(request.POST['DiaBP'])
        userBMI = int(request.POST['BMI'])
        userHeartRate = int(request.POST['HeartRate'])
        userGlucose = int(request.POST['Glucose'])

        if userGender == 'Male':
            genderBinary = 1
        else:
            genderBinary = 0
        
        if userBPMed == 'Yes':
            BPMedsBinary = 1
        else:
            BPMedsBinary = 0
        
        if userPreStroke == 'Yes':
            PreStrokeBinary = 1
        else:
            PreStrokeBinary = 0
        
        if userPreHyper == 'Yes':
            PreHyperBinary = 1
        else:
            PreHyperBinary = 0
        
        if userDiabi == 'Yes':
            DiabiBinary = 1
        else:
            DiabiBinary = 0

        predictionModel = pickle.load(open(r'C:\Project\HeartDiseasePrediction-20260422T062344Z-3-001\HeartDiseasePrediction\Source code\HeartDiseasePrediction\AnotherPickleFile','rb'))
        userInputList = [[genderBinary,userAge,smokerBinary,userCigrattes,BPMedsBinary,PreStrokeBinary,PreHyperBinary,DiabiBinary,userTotalCho,userSysBP,userDiaBP,userBMI,userHeartRate,userGlucose]]
        print(userInputList)
        numpyAray = np.array(userInputList)
        df = pd.DataFrame(numpyAray, columns = ['Sex_male','age','currentSmoker','cigsPerDay','BPMeds','prevalentStroke','prevalentHyp','diabetes','totChol','sysBP','diaBP','BMI','heartRate','glucose'])
        predictionValue = predictionModel.predict(df)
        print(predictionValue)
        return render(request, 'result.html',{'value':predictionValue[0]})
    else:
        return render(request,'index.html')
    
    
    
    