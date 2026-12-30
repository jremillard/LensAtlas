# Projection lens, 15 elements, focal length 1

- lens: US7663806B2/example-2
- source: US7663806B2
- example: Table 2 in text.md
- type: projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- half_field_deg: 60.3
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 15 elements and 4 aspheric surfaces. The focal length is 1, with a half field of 60.3 degrees.
The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 154.767 from surface 1.
- Stop: surface 14.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 60.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.39 | 1.116 | 1.491 / 57.6 | element 1, asphere |
| 2 | 54.08 | 1.366 | air | asphere |
| 3 | 8.023 | 0.479 | 1.713 / 53.9 | element 2 |
| 4 | 4.58 | 0.925 | air |  |
| 5 | 6.37 | 0.479 | 1.773 / 49.6 | element 3 |
| 6 | 3.511 | 1.615 | air |  |
| 7 | -79.3 | 0.481 | 1.805 / 25.4 | element 4 |
| 8 | 4.03 | 1.41 | air |  |
| 9 | 22.4 | 1.11 | 1.773 / 49.6 | element 5 |
| 10 | 2.757 | 1.964 | 1.689 / 31.1 | element 6 |
| 11 | -146.066 | 1.964 | air |  |
| 12 | 6.31 | 1.42 | 1.847 / 23.8 | element 7 |
| 13 | -6.99 | 0 | air |  |
| 14 | infinity | 0.195 | air | stop |
| 15 | -4.99 | 0.658 | 1.773 / 49.6 | element 8 |
| 16 | 5.931 | 0.048 | air |  |
| 17 | 3.21 | 0.923 | 1.487 / 70.2 | element 9 |
| 18 | -4.368 | 0.068 | air |  |
| 19 | -4.92 | 0.48 | 1.51 / 56.2 | element 10, asphere |
| 20 | -6.22 | 0.224 | air | asphere |
| 21 | -10.3 | 0.191 | 1.806 / 40.9 | element 11 |
| 22 | 3.52 | 1.332 | 1.497 / 81.6 | element 12 |
| 23 | -3.224 | 0.048 | air |  |
| 24 | -17 | 0.193 | 1.805 / 25.4 | element 13 |
| 25 | 4.6 | 1.292 | 1.497 / 81.6 | element 14 |
| 26 | -6.036 | 0.048 | air |  |
| 27 | 11.4 | 1.63 | 1.497 / 81.6 | element 15 |
| 28 | -3.94 | 1.476 | air |  |
| 29 | infinity | 4.106 | 1.517 / 64.2 | glass block or cover glass |
| 30 | infinity | 0.006548143 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1 | 1.464E-02 | 1.391E-03 | -7.448E-04 | 8.97E-05 | 4.66E-07 | -6.661E-07 | -6.529E-09 | 3.303E-09 | 4.719E-10 | -4.71E-11 |
| 2 | -1 | 1.888E-02 | -2.263E-03 | 2.328E-04 | -2.492E-05 | -2.738E-06 | 1.879E-07 | 6.61E-08 | -4.356E-09 | -3.551E-11 | -4.775E-12 |
| 19 | 0 | 0 | 1.38E-02 | 3.102E-03 | 3.367E-03 | -3.984E-03 | -1.449E-03 | 1.62E-03 | -2.626E-04 | -9.107E-05 | 2.152E-05 |
| 20 | 0 | 0 | 3.106E-02 | 5.378E-03 | -1.007E-03 | 2.838E-04 | -1.02E-03 | -7.308E-05 | -2.448E-05 | 2.364E-04 | -7.891E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- The text gives the F-numbers only as a range over all examples: 1.80 to 2.40.
- The table was read by an AI from the text of the patent and traced before it was taken.
