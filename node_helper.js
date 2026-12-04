const NodeHelper = require("node_helper");
const { execFile } = require("child_process");
const path = require("path");

module.exports = NodeHelper.create({
  start: function () {
    console.log("Starting node_helper for: " + this.name);
  },

  socketNotificationReceived: function (notification, payload) {
    if (notification === "RUN_PYTHON_SCRIPT") {
      this.runPython();
    }
  },

  runPython: function () {
    const scriptPath = path.join(__dirname, "progression.py");
    //update this if path to virtual environment changes
    const pyPath = path.join(__dirname, ".venv/Scripts/python.exe");

    // Use 'python3' (or path to your virtual environment's python binary)
    execFile([pyPath], [scriptPath] , (error, stdout, stderr) => {
      if (error) {
        console.error("Python Error:", stderr || error);
        return;
      }

      try {
        const result = JSON.parse(stdout.trim());
        this.sendSocketNotification("PROGRESSION_STATS", result);
      } catch (e) {
        // Fallback if your script prints plain text instead of JSON
        this.sendSocketNotification("PROGRESSION_STATS", { text: stdout.trim() });
      }
    });
  }
});
