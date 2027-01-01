// SPDX-License-Identifier: CC0-1.0

use wasm_bindgen::prelude::*;

struct Rng(u32);

impl Rng {
    fn new(seed: u32) -> Self {
        Self(if seed == 0 { 0x1234_5678 } else { seed })
    }

    fn next_f32(&mut self) -> f32 {
        let mut x = self.0;
        x ^= x << 13;
        x ^= x >> 17;
        x ^= x << 5;
        self.0 = x;
        (x as f32) / (u32::MAX as f32)
    }
}

#[wasm_bindgen]
pub struct CircleSim {
    width: f32,
    height: f32,
    data: Vec<f32>,
}

#[wasm_bindgen]
impl CircleSim {
    #[wasm_bindgen(constructor)]
    pub fn new(width: f32, height: f32, count: usize, seed: u32) -> Self {
        let mut rng = Rng::new(seed);
        let mut data = Vec::with_capacity(count * 6);

        for _ in 0..count {
            data.push(rng.next_f32() * width);
            data.push(rng.next_f32() * height);
            data.push(rng.next_f32() * 32.0 + 8.0);
            data.push((rng.next_f32() - 0.5) * 0.6);
            data.push((rng.next_f32() - 0.5) * 0.6);
            data.push((rng.next_f32() * 4.0).floor());
        }

        Self {
            width,
            height,
            data,
        }
    }

    pub fn resize(&mut self, width: f32, height: f32) {
        self.width = width;
        self.height = height;
    }

    pub fn step(&mut self) {
        for c in self.data.chunks_exact_mut(6) {
            let r = c[2];
            c[0] += c[3];
            c[1] += c[4];

            if c[0] < -r {
                c[0] = self.width + r;
            } else if c[0] > self.width + r {
                c[0] = -r;
            }

            if c[1] < -r {
                c[1] = self.height + r;
            } else if c[1] > self.height + r {
                c[1] = -r;
            }
        }
    }

    pub fn ptr(&self) -> *const f32 {
        self.data.as_ptr()
    }

    pub fn len(&self) -> usize {
        self.data.len()
    }
}
