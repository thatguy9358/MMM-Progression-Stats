//MMM-Progression-Stats.js

Module.register("MMM-Progression-Stats",{
    //Deafults
    defaults:{
        updateInterval: 120000 // Run every two minutes
    },

    start: function() {
        //Run script on intilization
        this.data= null;
        this.sendSocketNotification("RUN_PYTHON_SCRIPT");
        
        //Re run periodically
        setInterval(() => {
            this.sendSocketNotification("RUN_PYTHON_SCRIPT");
        }, this.config.updateInterval);
    },

    socketNotificationReceived: function (notification, payload) {
        if (notification == "PROGRESSION_STATS"){
            this.data = payload;
            this.updateDom();
        }
    },
    
    getDom: function(){
        const wrapper = document.createElement("div");

        wrapper.interHTML =
        '<h1> Weightlifting Stats</h1>\nTotal Pounds Lifted: ${this.data.total_lbs}\nPounds Lifted This Year: ${this.data.yearly_lbs}\n';
        return wrapper;
    }
});