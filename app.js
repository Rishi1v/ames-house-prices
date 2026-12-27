const byId = id => document.getElementById(id);
const money = n => n.toLocaleString("en-US", {style:"currency", currency:"USD", maximumFractionDigits:0});
const settings = [
  ["Above-ground living area", 500, 3500, 50, " ft²"],
  ["Lot size", 2000, 25000, 100, " ft²"],
  ["Year built", 1880, 2009, 1, ""],
  ["Overall quality", 1, 10, 1, " / 10"],
  ["Garage capacity", 0, 4, 1, " cars"],
  ["Basement area", 0, 2500, 50, " ft²"]
];

function estimate(values) {
  return Math.exp(values.reduce((sum, x, i) => sum + x * model.weights[i], model.bias));
}

const sliders = settings.map(([name, min, max, step], i) => {
  const label = document.createElement("label");
  const input = document.createElement("input");
  Object.assign(input, {type:"range", id:"x"+i, min, max, step});
  label.htmlFor = input.id;
  label.append(name, document.createElement("b"));
  input.addEventListener("input", render);
  byId("fields").append(label, input);
  return input;
});

function render() {
  const values = sliders.map((slider, i) => {
    const n = slider.valueAsNumber;
    const unit = i === 4 && n === 1 ? " car" : settings[i][4];
    const text = (i === 2 ? String(n) : n.toLocaleString("en-US")) + unit;
    slider.previousElementSibling.lastChild.textContent = text;
    slider.setAttribute("aria-valuetext", text);
    return n;
  });
  byId("price").textContent = money(estimate(values));
}

function reset() {
  sliders.forEach((s, i) => { s.value = [1500, 9500, 1975, 6, 2, 1000][i]; });
  render();
}

byId("reset").onclick = reset;
byId("test").textContent = "2010 validation · " + model.test + " sales";
byId("mae").textContent = money(model.mae);
byId("baseline").textContent = money(model.baseline);
byId("bar").style.width = 100 * model.mae / model.baseline + "%";
reset();
