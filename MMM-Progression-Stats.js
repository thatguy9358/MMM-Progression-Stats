//MMM-Progression-Stats.js

Module.register("MMM-Progression-Stats",{
    //Deafults
    defaults:{
        updateInterval: 120000 // Run every two minutes
    },

    init: function(){
        Log.log(this.name + "is initializing");
    },

    start: function() {
        //Run script on intilization
        this.lb_data= "Running analysis";
        console.log('Running Startup');
        this.sendSocketNotification("RUN_PYTHON_SCRIPT");
        
        //Re run periodically
        setInterval(() => {
            console.log('running refresh');
            this.sendSocketNotification("RUN_PYTHON_SCRIPT");
        }, this.config.updateInterval);
    },

    socketNotificationReceived: function (notification, payload) {
        if (notification == "PROGRESSION_STATS"){
            console.log('data received');
            Log.log(this.name + " received a socket notification: " + notification + " - Payload: " + JSON.stringify(payload));
            this.lb_data = payload;
            this.updateDom();
        }
    },
    
    getDom: function(){
        var wrapper = document.createElement("div");
         wrapper.innerHTML =
        `<h1> Weightlifting Stats</h1><br>Total Pounds Lifted: ${this.data.total_lbs}<br>Pounds Lifted This Year: ${this.data.yearly_lbs}<br>`;
        return wrapper;
    }
});