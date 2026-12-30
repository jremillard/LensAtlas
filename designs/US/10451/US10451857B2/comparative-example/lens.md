# Projection zoom lens, 14 elements, 13 to 19.6 mm, f/2.55 to 3.34

- lens: US10451857B2/comparative-example
- source: US10451857B2
- example: Comparative example, in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 13 to 19.6
- f_number: 2.55 to 3.34
- half_field_deg: 42.1
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Ricoh from the patent "Projection zoom lens". It has 14 elements with 4
aspheric surfaces. The focal length is 13 to 19.6 mm at f/2.55 to 3.34, with a half field of 42.1
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d13 | d15 | d20 | d27 | object distance |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 13 | 2.55 | 42.1 | 7.36 | 12.45 | 16.12 | 1.95 | 31.779 | 1600 |
| 2 | not given | not given | not given | 18.19 | 4.11 | 9.19 | 6.39 | 33.068 | 1600 |
| 3 | 19.6 | 3.34 | not given | 25.2 | 0.92 | 0.8 | 10.96 | 32.814 | 1600 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.418 | 2.3 | 1.834 / 37.3 |  |
| 2 | 26.303 | 3.95 | air |  |
| 3 | -125.028 | 4 | 1.53159 / 55.7 | asphere |
| 4 | 732.97 | 3 | air | asphere |
| 5 | 32.238 | 2 | 1.84666 / 23.8 |  |
| 6 | 26.356 | d6 | air |  |
| 7 | -118.84 | 3.87 | 1.74077 / 27.8 |  |
| 8 | -45.762 | 0.3 | air |  |
| 9 | 184.166 | 1.5 | 1.497 / 81.5 |  |
| 10 | 15.966 | 6.22 | air |  |
| 11 | -502.581 | 4.97 | 1.64769 / 33.8 |  |
| 12 | -23.374 | 1.8 | 1.7725 / 49.6 |  |
| 13 | 104.119 | d13 | air |  |
| 14 | 92.233 | 4.37 | 1.72 / 46.0 |  |
| 15 | -54.778 | d15 | air |  |
| 16 | 35.578 | 3 | 1.6935 / 53.2 |  |
| 17 | 97.371 | 1.86 | air |  |
| 18 | 28.242 | 5.18 | 1.497 / 81.5 |  |
| 19 | -44.018 | 0.3 | air |  |
| 20 | infinity | d20 | air |  |
| 21 | -96.119 | 1.5 | 1.834 / 37.3 |  |
| 22 | 13.419 | 4.35 | 1.48749 / 70.4 |  |
| 23 | -59.541 | 2.52 | air |  |
| 24 | -14.189 | 1.93 | 1.8061 / 40.9 |  |
| 25 | -26.646 | 0.3 | air |  |
| 26 | 71.938 | 5.33 | 1.48749 / 70.4 | asphere |
| 27 | -16.428 | d27 | air | asphere |
| 28 | infinity | 1 | 1.5168 / 64.1 | plane plate |
| 29 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 7.8668E-05 | -1.5618E-07 | 2.4809E-10 | 2.7642E-15 | -4.8267E-16 | 4.5637E-19 | -1.5639E-22 |
| 4 | 0 | 8.1152E-05 | -7.1789E-08 | -1.2676E-10 | 6.7859E-13 | 7.8175E-16 | -5.5994E-18 | 4.4762E-21 |
| 26 | 0 | -1.0294E-05 | 2.3078E-08 | 2.5604E-10 | 6.4445E-12 | 0 | 0 | 0 |
| 27 | 0 | 1.7947E-05 | 1.4301E-07 | -7.5248E-10 | 1.1398E-11 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13 | mm | 0.111 | printed | Table 155 |
| f_3 | focal length | position 3 | 19.6 | mm | 0.167 | printed | Table 155 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints Bf in place of the distance between the last lens and the cover glass and gives
  no numbers for it. It is calculated here from the paraxial image, for the printed projection
  distance of 1600 mm.
- The rays that reach the display are not parallel to the axis: the lens is sharp up to the edge of
  the picture if the exit pupil lies 40 to 90 mm in front of the display (found by ray tracing).
- This is the comparative example of the patent. It is less sharp than the others.
- The table was read by an AI from the text of the patent and traced before it was taken.
