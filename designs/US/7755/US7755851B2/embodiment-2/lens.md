# Miniature camera lens, 4 elements, 5.15 mm

- lens: US7755851B2/embodiment-2
- source: US7755851B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.15
- f_number: not given
- half_field_deg: 30.25
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Subminiature imaging
optical system". It has 4 elements and 8 aspheric surfaces. The focal length is 5.15 mm, with a half
field of 30.25 degrees.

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
- Half field: 30.25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.9718 | 0.6696 | 1.544 / 55.9 | element 1, asphere |
| 2 | -27.967 | 0.0731 | air | asphere |
| 3 | 3.4409 | 0.4688 | 1.632 / 23.3 | element 2, asphere |
| 4 | 1.5135 | 0.5952 | air | asphere |
| 5 | 12.8034 | 0.4337 | 1.632 / 23.3 | element 3, asphere |
| 6 | 11.4762 | 0.8337 | air | asphere |
| 7 | 2.1428 | 0.9125 | 1.544 / 15.972 | element 4, asphere |
| 8 | 2.418 | 1 | air | asphere |
| 9 | infinity | 0.3 | 1.523 / 54.3 |  |
| 10 | infinity | 0.4334 | air |  |
| 11 | infinity | 0.004074 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 1 | 0 | -8.511E-02 |
| 2 | 0 | -1.724E-01 |
| 3 | 0 | -8.622E-02 |
| 4 | 0 | -3.77E-02 |
| 5 | 0 | -7.512E-02 |
| 6 | 0 | -4.779E-02 |
| 7 | 0 | -9.147E-02 |
| 8 | 0 | 1.139E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.15 | mm | 0.0206 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
