# Miniature camera lens, 4 elements, 1.74 mm, f/2.41

- lens: US8941772B2/embodiment-3
- source: US8941772B2
- example: Embodiment 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.74
- f_number: 2.41
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 1.74 mm at f/2.41.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.86 | 0.28 | 1.5346 / 56.16 | element 1, asphere |
| 2 | 2.211 | 0.115 | air | asphere |
| 3 | 1.098 | 0.2 | 1.5346 / 56.16 | element 2, asphere |
| 4 | 1.098 | 0.202 | air | asphere |
| 5 | -1.502 | 0.378 | 1.5346 / 56.16 | element 3, asphere |
| 6 | -0.391 | 0.02 | air | asphere |
| 7 | 104.897 | 0.261 | 1.5346 / 56.16 | element 4, asphere |
| 8 | 0.452 | 0.12 | air | asphere |
| 9 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 10 | infinity | 0.415 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -3.025 | 2.177E-01 | -8.872E-01 | -7.061E+00 | -1.026E+01 | 0 | 0 | 0 |
| 2 | -36.95 | -1.379E+00 | -2.551E+00 | -4.31E+00 | 5.293E+01 | 0 | 0 | 0 |
| 3 | -11.04 | -1.121E+00 | -9.762E+00 | -2.261E+00 | 2.446E+02 | 0 | 0 | 0 |
| 4 | 1.544 | -4.286E-01 | -8.324E+00 | 9.874E+00 | 1.156E+02 | -1.186E+02 | 0 | 0 |
| 5 | -25.62 | 9.979E-02 | -2.732E+00 | 7.564E+01 | -8.263E+02 | 4.4E+03 | -1.162E+04 | 1.264E+04 |
| 6 | -3.943 | -1.293E+00 | 6.545E+00 | -1.379E+01 | 2.042E+01 | 1.122E+02 | -4.084E+02 | 3.131E+02 |
| 7 | 0 | -1.6E+00 | 2.889E+00 | -1.195E+00 | 8.953E-01 | -1.774E+00 | -2.413E+00 | 3.475E+00 |
| 8 | -7.364 | -1.251E+00 | 3.134E+00 | -6.197E+00 | 8.038E+00 | -6.68E+00 | 3.234E+00 | -7.514E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.74 | mm | 0.00696 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
