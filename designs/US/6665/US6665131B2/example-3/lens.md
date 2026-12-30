# Scanner lens, 14 elements, 103.013 mm, magnification -0.8664

- lens: US6665131B2/example-3
- source: US6665131B2
- example: Example 3, table 3, in text.md
- type: scanner lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 103.013
- magnification: -0.8664
- wavelength_um: 0.5461
- reading: AI

## Description

A scanner lens by Nikon Corporation from the patent "Imaging optical system". It has 14 elements
with spherical surfaces only. The focal length is 103.013 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).

## System

- Object at a distance of 164.135 from surface 1.
- Stop: surface 11.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 219.77254 | 5 | 1.49926 / 82.52 | element 1 |
| 2 | -148.18935 | 2 | 1.518723 / 64.1 | element 2 |
| 3 | 1750.9773 | 0.2 | air |  |
| 4 | 53.00255 | 2 | 1.529262 / 51.35 | element 3 |
| 5 | 27.99461 | 7 | 1.595274 / 67.87 | element 4 |
| 6 | 132.47971 | 0.2 | air |  |
| 7 | 37.69956 | 6.3 | 1.595274 / 67.87 | element 5 |
| 8 | 311.50498 | 2 | 1.516786 / 54.55 | element 6 |
| 9 | 18.49513 | 5.5 | 1.595274 / 67.87 | element 7 |
| 10 | 22.01468 | 12.5 | air |  |
| 11 | infinity | 12.4 | air | stop |
| 12 | -21.63225 | 5.4 | 1.529262 / 51.35 | element 8 |
| 13 | -17.30809 | 2.1 | 1.549827 / 53.48 | element 9 |
| 14 | -186.40078 | 6.5 | 1.595274 / 67.87 | element 10 |
| 15 | -37.62083 | 0.2 | air |  |
| 16 | -141.20924 | 7 | 1.595274 / 67.87 | element 11 |
| 17 | -28.30091 | 2 | 1.529262 / 51.35 | element 12 |
| 18 | -49.04503 | 0.2 | air |  |
| 19 | -1966.1119 | 2 | 1.518723 / 64.1 | element 13 |
| 20 | 54.10193 | 6.5 | 1.49926 / 82.52 | element 14 |
| 21 | -168.57398 | 50 | air |  |
| 22 | infinity | 0.8 | 1.520327 / 58.9 | shield glass |
| 23 | infinity | 83.04617 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 103.013 | mm | 0.412052 | printed | Example 3, table 3, in text.md |
| bf | paraxial image from the last surface |  | 83.04617 | mm | 0.618078 | printed | Example 3, table 3, in text.md |
| m | magnification |  | -0.8664 |  | 0.004 | printed | example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table also prints the indexes at the g, C, F and s lines.
- The table was read by an AI from the text of the patent and traced before it was taken.
