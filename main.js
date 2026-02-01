import { loadPyodide } from "https://cdn.jsdelivr.net/pyodide/v0.25.1/full/pyodide.mjs";

const pyodide = await loadPyodide();

await pyodide.loadPackage(["numpy", "matplotlib"]);

async function runSolver(potential) {
  // Fetch Python file
  const response = await fetch("solver.py");
  const code = await response.text();

  // Write into Pyodide FS
  pyodide.FS.writeFile("solver.py", code);

  // Run it (defines functions)
  pyodide.runPython("import solver");

  // Call function
  const plot = pyodide.runPython(`
	  solver.stateVisualiser("${potential}")
	  `)
  document.getElementById("plot").innerHTML = plot
}

export { runSolver };
