# Zoom projection lens, 11 elements, 1 mm

- lens: US7542213B2/table-11
- source: US7542213B2
- example: Table 11, in text.md
- type: zoom projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: 30.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Fujinon Corporation from the patent "Projecting zoom lens and projection
display device". It has 11 elements and 2 aspheric surfaces. The focal length is 1 mm, with a half
field of 30.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 30.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.52 | 0.0557 | 1.70336 / 56.3 | element 1 |
| 2 | 0.9535 | 0.2888 | air |  |
| 3 | -5.8498 | 0.0395 | 1.67005 / 58 | element 2 |
| 4 | 2.3556 | 0.4881 | air |  |
| 5 | 314.1502 | 0.1344 | 1.77691 / 26.2 | element 3 |
| 6 | -3.3862 | 0.0093 | air |  |
| 7 | 1.9315 | 0.3131 | 1.835 / 37.7 | element 4 |
| 8 | -1.5514 | 0.0395 | 1.835 / 23.3 | element 5 |
| 9 | -4.7592 | 0.6985 | air |  |
| 10 | 1.4598 | 0.1511 | 1.49482 / 80.8 | element 6 |
| 11 | -1.9515 | 0.0127 | air |  |
| 12 | 3.8888 | 0.0697 | 1.835 / 44.5 | element 7, asphere |
| 13 | 0.8715 | 0.2215 | air | asphere |
| 14 | -0.5144 | 0.0395 | 1.83499 / 24 | element 8 |
| 15 | 5.2763 | 0.3202 | 1.52536 / 76.1 | element 9 |
| 16 | -0.7157 | 0.0093 | air |  |
| 17 | -24.0001 | 0.2953 | 1.58653 / 66.7 | element 10 |
| 18 | -1.0818 | 0.0139 | air |  |
| 19 | 3.2535 | 0.2384 | 1.835 / 29 | element 11 |
| 20 | -4.2 | 0.4645 | air |  |
| 21 | infinity | 1.3007 | 1.51633 / 64.1 |  |
| 22 | infinity | -0.003354 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -0.4131 | -1.3992E-01 | 9.5225E-03 | 1.3179E-02 | -4.4864E-03 |
| 13 | -0.0395 | -2.2704E-02 | 3.3623E-03 | -7.5512E-05 | -1.1795E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Table 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
