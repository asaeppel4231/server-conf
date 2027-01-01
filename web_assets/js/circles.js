/* Copyright (c) 2027 asaeppel4231 and forgejo_admin */
/* SPDX-License-Identifier: MIT */

import initWasm, { CircleSim } from "/js/background_circles.js";

const canvas = document.getElementById("background_circles");
const ctx = canvas.getContext("2d");

const colors = [
  "rgba(255, 0, 170, 0.35)",  // Magenta
  "rgba(255, 215, 0, 0.30)",  // Yellow
  "rgba(0, 229, 255, 0.25)",  // Cyan
  "rgba(168, 85, 247, 0.30)"  // Violet
];

async function run() {
  const wasm = await initWasm();

  let w = (canvas.width = window.innerWidth);
  let h = (canvas.height = window.innerHeight);
  const count = Math.min(60, Math.floor((w * h) / 22000));
  const seed = Math.floor(Math.random() * 0xffffffff);

  const sim = new CircleSim(w, h, count, seed);

  window.addEventListener("resize", () => {
    w = canvas.width = window.innerWidth;
    h = canvas.height = window.innerHeight;
    sim.resize(w, h);
  });

  function draw() {
    sim.step();

    // Zero-copy view into Rust WebAssembly linear memory
    const data = new Float32Array(wasm.memory.buffer, sim.ptr(), sim.len());

    ctx.clearRect(0, 0, w, h);
    for (let i = 0; i < data.length; i += 6) {
      ctx.beginPath();
      ctx.arc(data[i], data[i + 1], data[i + 2], 0, Math.PI * 2);
      ctx.fillStyle = colors[data[i + 5] | 0];
      ctx.fill();
    }

    requestAnimationFrame(draw);
  }

  draw();
}

run();
