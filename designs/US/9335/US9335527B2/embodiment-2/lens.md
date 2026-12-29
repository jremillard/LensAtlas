# Camera lens, 9 elements, 4.87 mm, f/3.17

- lens: US9335527B2/embodiment-2
- source: US9335527B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.87
- f_number: 3.17
- half_field_deg: 40.37
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Zoom lens and electronic apparatus
including the same". It has 9 elements and 8 aspheric surfaces. The focal length is 4.87 mm at
f/3.17, with a half field of 40.37 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.37 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.47 | 0.5 | 1.9650826 / 18.75 | element 1 |
| 2 | 14.4 | 2.45 | 1.5928244 / 68.62 | element 2 |
| 3 | -81.18 | 0.511 | air | asphere |
| 4 | -40.59 | 0.4 | 1.7853308 / 41.57 | element 3 |
| 5 | 5.471 | 1.8236 | air | asphere |
| 6 | 62.84 | 0.6 | 1.5312001 / 56.5 | element 4, asphere |
| 7 | 8.244 | 0.13 | air | asphere |
| 8 | 10.656 | 1.2 | 2.1042006 / 17 | element 5 |
| 9 | 25.63 | 12.404 | air |  |
| 10 | 4.88 | 1.32 | 1.5891301 / 61.24 | element 6, asphere |
| 11 | -13.49 | 0.1 | air | asphere |
| 12 | 5.315 | 1.15 | 1.4969971 / 81.61 | element 7 |
| 13 | 10.07 | 0.46 | 1.7847003 / 26.3 | element 8 |
| 14 | 3.28 | 4.686 | air |  |
| 15 | 27.25 | 1.65 | 1.5312001 / 56.51 | element 9, asphere |
| 16 | -14.44 | 3.46 | air | asphere |
| 17 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 18 | infinity | 0.3 | air |  |
| 19 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 20 | infinity | 0.364 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -4.96168 | 1.49E-05 | 2.48E-07 | -9.48E-09 | 1.07E-10 |
| 5 | -0.34127 | 6.99E-04 | 6.03E-05 | 4.2E-06 | -1.99E-07 |
| 6 | 10 | -1.23E-03 | 2.27E-04 | -1.23E-05 | 1.28E-07 |
| 7 | 0.144578 | -2.39E-03 | 1.64E-04 | -1.3E-05 | 2.55E-07 |
| 10 | -0.6742 | -3.85E-04 | 2.65E-06 | -4.76E-06 | -4.32E-07 |
| 11 | -0.87862 | 4.33E-04 | 3.2E-06 | -7.13E-06 | -3.05E-07 |
| 15 | 9.960815 | 1.63E-03 | -1.83E-04 | 9.81E-06 | -2.16E-07 |
| 16 | -2.60425 | 2.46E-03 | -2.66E-04 | 1.31E-05 | -2.64E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.87 | mm | 0.0195 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
