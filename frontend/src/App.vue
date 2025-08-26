<template>
  <div class="app">
    <h1>F1 Driver Comparison</h1>

    <!-- Controls -->
    <div class="controls">
      <label>
        Year:
        <select v-model="year">
          <option>2021</option>
          <option>2022</option>
          <option>2023</option>
          <option>2024</option>
        </select>
      </label>

      <label>
        Race:
        <select v-model="race">
          <option value="Italian Grand Prix">Italian GP</option>
          <option value="Monaco Grand Prix">Monaco GP</option>
          <option value="British Grand Prix">British GP</option>
        </select>
      </label>

      <label>
        Driver 1:
        <select v-model="driver1">
          <option value="VER">Verstappen</option>
          <option value="HAM">Hamilton</option>
          <option value="LEC">Leclerc</option>
        </select>
      </label>

      <label>
        Driver 2:
        <select v-model="driver2">
          <option value="VER">Verstappen</option>
          <option value="HAM">Hamilton</option>
          <option value="LEC">Leclerc</option>
        </select>
      </label>

      <button @click="fetchData">Load Data</button>
    </div>

    <!-- Plot container -->
    <div id="plot" style="width:100%; height:600px;"></div>
  </div>
</template>

<script>
import Plotly from "plotly.js-dist";

export default {
  name: "App",
  data() {
    return {
      year: 2024,
      race: "Italian Grand Prix",
      driver1: "VER",
      driver2: "LEC",
      lapData: null
    };
  },
  methods: {
    async fetchData() {
      const url = `http://127.0.0.1:5000/compare?year=${this.year}&race=${encodeURIComponent(this.race)}&d1=${this.driver1}&d2=${this.driver2}`;
      const res = await fetch(url);
      this.lapData = await res.json();
      this.drawPlot();
    },
    drawPlot() {
      if (!this.lapData) return;

      const d1 = this.lapData.drivers[this.driver1];
      const d2 = this.lapData.drivers[this.driver2];

      const trace1 = {
        x: d1.laps,
        y: d1.times,
        mode: "lines+markers",
        name: this.driver1,
        line: { color: "red" }
      };

      const trace2 = {
        x: d2.laps,
        y: d2.times,
        mode: "lines+markers",
        name: this.driver2,
        line: { color: "blue" }
      };

      Plotly.newPlot("plot", [trace1, trace2], {
        title: `${this.driver1} vs ${this.driver2} - ${this.race} ${this.year}`,
        xaxis: { title: "Lap Number" },
        yaxis: { title: "Lap Time (s)" }
      });
    }
  },
  mounted() {
    this.fetchData(); // load default data on start
  }
};
</script>

<style>
.app {
  padding: 20px;
  font-family: Arial, sans-serif;
}
.controls {
  margin-bottom: 20px;
}
label {
  margin-right: 15px;
}
button {
  margin-left: 10px;
}
</style>
