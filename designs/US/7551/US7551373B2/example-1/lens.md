# Camera lens, 4 elements, 1 mm

- lens: US7551373B2/example-1
- source: US7551373B2
- example: Example 1, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup optical system". It has 4
elements and 4 aspheric surfaces. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.451495 behind surface 6, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.63381 | 0.62999 | 1.77249 / 49.6 | element 1 |
| 2 | 2.82026 | 1.86897 | air |  |
| 3 | -10.74864 | 0.55999 | 1.53048 / 55.72 | element 2, asphere |
| 4 | 1.94062 | 0.94499 | air | asphere |
| 5 | 3.54825 | 1.17598 | 1.80518 / 25.42 | element 3 |
| 6 | -5.71192 | 0.90299 | air |  |
| 7 | infinity | 0.89599 | air | stop |
| 8 | 13.75076 | 1.07098 | 1.53048 / 55.72 | element 4, asphere |
| 9 | -1.38598 | 0.80416 | air | asphere |
| 10 | infinity | 0.85399 | 1.546 / 59.2 |  |
| 11 | infinity | 0.21 | 1.5255 / 58.6 |  |
| 12 | infinity | 0.604154 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 3.4218217E-02 | -3.1262495E-03 | -3.668106E-04 | 9.3735651E-05 |
| 4 | 0 | 6.4929823E-05 | 4.0967634E-02 | -2.2454456E-02 | 4.0608674E-03 |
| 8 | 0 | -9.0511761E-02 | 5.9798747E-02 | -2.5137363E-02 | 4.1193885E-03 |
| 9 | 0 | 7.7338867E-02 | -8.5749292E-02 | 7.6864636E-02 | -1.2366457E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
