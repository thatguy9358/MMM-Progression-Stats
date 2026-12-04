import pandas
import datetime
import json
import numpy as np

#GLOBAL VARIABLES
CURRENT_DATA = './modules/MMM-Progression-Stats/progression_data.csv'
PAST_RESULTS = './modules/MMM-Progression-Stats/results.json'

rfile = open(PAST_RESULTS,mode='r')
past_results = json.load(rfile)
data = pandas.read_csv(CURRENT_DATA)

def checkdate():
    #Get most recent date from data
    ddate = datetime.datetime.strptime(data.iloc[1,0], "%Y-%m-%d")
    #Get date from results
    rdate = datetime.datetime.strptime(past_results["date"], "%Y-%m-%d")
    #Get most recent time from data
    dtime = datetime.datetime.strptime(data.iloc[1,1], "%H:%M:%S")
    #Get Time from Results
    rtime = datetime.datetime.strptime(past_results["time"], "%H:%M:%S")
    #check to see if date is newer than results
    if( ddate > rdate):
        return 1 #newer date found
    elif(ddate == rdate and dtime > rtime):
        return 1 #dates matched but newer time found
    else:
        return 0 #same date without a newer time means no new data

def total_lbs():
    result = 0
    #get lbs column in numpy array
    lbs = data['Weight'].to_numpy()
    #get reps column in numpy array
    reps = data['Repetitions'].to_numpy()
    #multiply arrays and take sum of elements
    temp = reps * lbs
    result = str(np.nansum(temp.astype(int)))
    return result

def lbs_this_year():
    year = datetime.datetime.now().year
    result = 0
    for row in data.itertuples():
        #if not in current year break
        if(year != datetime.datetime.strptime(row.Date,"%Y-%m-%d").year):
            break
        #make sure values aren't nan
        elif(str(row.Repetitions) != 'nan' and str(row.Weight) !='nan'):
            result += row.Repetitions * row.Weight
    return result

def max_squat(alltime):
    alltime_max = [int(alltime), '0'] 
    result = 0
    for row in data.itertuples():
        temp = 0
        #if "Squat" in row.'Exercise Name':
        if("Squat" in str(row._5)):
            #if squat use this formula
            if(str(row._5) == "Barbell Squat"):
               #brzycki Formula
               temp = (row.Weight * 36) / (37 - row.Repetitions)
            #if front squat use this formula
            elif(str(row._5) == "Barbell Front Squat"):
                #Brzycki Formula divided by .85 (common consenus is to divide by .85)
                temp = ((row.Weight * 36) / (37 - row.Repetitions)) / .85
            #see if this row is new enough to qualify for recent 1rm
            if(abs(datetime.datetime.strptime(row.Date,"%Y-%m-%d") - datetime.datetime.now())<= datetime.timedelta(days=30)) and temp > result:
                result = temp
            #check against alltime
            if( temp >= alltime_max[0]):
                alltime_max[0] = temp
                alltime_max[1] = row.Date
    return(result,alltime_max)

def max_bench():
    alltime_max = [0, '0'] 
    result = 0
    for row in data.itertuples():
        temp = 0
        #See if Barbell Bench
        if(str(row._5) == "Barbell Bench Press"):
            #brzycki Formula
            temp = (row.Weight * 36) / (37 - row.Repetitions)
        #see if this row is new enough to qualify for recent 1rm
        if(abs(datetime.datetime.strptime(row.Date,"%Y-%m-%d") - datetime.datetime.now())<= datetime.timedelta(days=30)) and temp > result:
            result = temp
        #check against alltime
        if( temp >= alltime_max[0]):
            alltime_max[0] = temp
            alltime_max[1] = row.Date
    return(result,alltime_max)

def max_deadlift():
    alltime_max = [0, '0'] 
    result = 0
    for row in data.itertuples():
        temp = 0
        #See if Barbell Deadlift
        if(str(row._5) == "Barbell Deadlift"):
            #brzycki Formula
            temp = (row.Weight * 36) / (37 - row.Repetitions)
        #see if this row is new enough to qualify for recent 1rm
        if(abs(datetime.datetime.strptime(row.Date,"%Y-%m-%d") - datetime.datetime.now())<= datetime.timedelta(days=30)) and temp > result:
            result = temp
        #check against alltime
        if( temp >= alltime_max[0]):
            alltime_max[0] = temp
            alltime_max[1] = row.Date
    return(result,alltime_max)

def total_pullups():
    alltime = 0
    year = 0
    for row in data.itertuples():
        #See if chinup or pullup
        if(str(row._5) == "Chinup" or str(row._5)=="Pullup"):
            if( datetime.datetime.strptime(row.Date,"%Y-%m-%d").year == datetime.datetime.now().year):
                year += int(row.Repetitions)
                alltime += int(row.Repetitions)
            else:
                alltime += int(row.Repetitions)
    return(year, alltime)

def get_updates():
    results = {}
    #Get newest date value
    results["date"] = data.iloc[1,0]
    #Get newest time value
    results["time"] = data.iloc[1,1]
    #Update total pounds
    results["total_lbs"] = total_lbs()
    #Update Yearly Lbs
    results['yearly_lbs'] = lbs_this_year()
    #Get Max Squat values
    squats = max_squat(past_results["squat_alltime"])
    results["squat_recent"] = (squats[0])
    results["squat_alltime"] =(squats[1])
    #Get bench Maxes
    bench= max_bench()
    results["Bench_recent"] = (bench[0])
    results["Bench_alltime"] =(bench[1])
    #get deadlift maxes
    deadlift=max_deadlift()
    results["deadlift_recent"] = (deadlift[0])
    results["deadlift_alltime"] =(deadlift[1])
    #Pullup stats
    pullups = total_pullups()
    results["year_pullups"] = pullups[0]
    results["total_pullups"] = pullups[1]
    return results

def main():
    #check to see if there is new data
    if checkdate():
        #Get Updated results
        new_results = get_updates()
        #Write Results to file
        file = open(PAST_RESULTS, "w", encoding="utf-8")
        json.dump(new_results, file, indent=4)
        print(json.dumps(new_results))
        return 1
    else:
        #if there is no new data just return current results file
        print(json.dumps(past_results))
        return 1





main()