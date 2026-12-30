# Camera lens, 9 elements, 3.285 mm

- lens: US11892597B2/embodiment-3
- source: US11892597B2
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.285
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Changzhou Raytech Optronics Co., Ltd. from the patent "Camera optical lens". It has
9 elements and 3 aspheric surfaces. The focal length is 3.285 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.099 | 0.303 | 1.5584 / 54.16 | element 1 |
| 2 | 3.614 | 0.017 | air | asphere |
| 3 | 2.097 | 0.2 | 1.6165 / 30.97 | element 2, asphere |
| 4 | 1.611 | 0.177 | air | asphere |
| 5 | 3.377 | 0.359 | 1.5584 / 54.16 | element 3 |
| 6 | -6.534 | 0.058 | air |  |
| 7 | -11.631 | 0.186 | 1.575 / 41.49 | element 4 |
| 8 | -11.983 | 0.385 | air |  |
| 9 | -27.335 | 0.419 | 1.5474 / 53.63 | element 5 |
| 10 | -5.294 | 0.22 | air |  |
| 11 | -1.904 | 0.09 | 1.7283 / 28.41 | element 6 |
| 12 | -4.802 | 0.015 | air |  |
| 13 | -138.731 | 0.287 | 1.6165 / 30.97 | element 7 |
| 14 | -16.28 | 0.045 | air |  |
| 15 | 1.716 | 0.615 | 1.5644 / 43.75 | element 8 |
| 16 | 15.411 | 0.46 | air |  |
| 17 | 16.033 | 0.2 | 1.5584 / 54.16 | element 9 |
| 18 | 1.237 | 0.147 | air |  |
| 19 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 20 | infinity | 0.206 | air | to the image |

Materials are index / Abbe number.

| surface | K | A14 | A16 | A18 |
|---|---|---|---|---|
| 2 | 0.575 | 7.25E-01 | 0 | 0 |
| 3 | 0.595 | 1.585E+00 | 1.795E+00 | 0 |
| 4 | 0.315 | 6.15E-01 | 1.075E+00 | 1.245E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.285 | mm | 0.0131 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
