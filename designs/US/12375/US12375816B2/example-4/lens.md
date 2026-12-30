# Camera lens, 8 elements, 1.68 mm

- lens: US12375816B2/example-4
- source: US12375816B2
- example: Example 4, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.68
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Image pickup system". It has 8 elements and
5 aspheric surfaces. The focal length is 1.68 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.965 behind surface 8, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 137.12 | 1 | 1.851 / 40.1 | element 1 |
| 2 | 8.22 | 5.13 | air |  |
| 3 | 14.98 | 1 | 1.583 / 59.4 | element 2, asphere |
| 4 | 5.1 | 2.55 | air | asphere |
| 5 | 9.11 | 0.8 | 1.516 / 64.1 | element 3 |
| 6 | 3.97 | 3.28 | air |  |
| 7 | -3.56 | 0.71 | 1.516 / 64.1 | element 4, asphere |
| 8 | -4.02 | 1.93 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | 9.23 | 2.1 | 1.673 / 32.1 | element 5 |
| 11 | -13.9 | 3.04 | air |  |
| 12 | 8.45 | 3.03 | 1.703 / 52.4 | element 6 |
| 13 | -4.26 | 0.5 | 1.923 / 20.9 | element 7 |
| 14 | 9.75 | 0.2 | air |  |
| 15 | 5.85 | 3.79 | 1.583 / 59.4 | element 8, asphere |
| 16 | -5.37 | 2.1 | air | asphere |
| 17 | infinity | 0.65 | 1.516 / 64.1 |  |
| 18 | infinity | 1.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.993E-04 | -1.433E-06 | 8.854E-09 | -3.173E-11 | 5.492E-14 | 0 | 0 |
| 4 | 0 | -9.495E-06 | -1.551E-05 | 2.363E-07 | -7.758E-10 | 0 | 0 | 0 |
| 7 | 0 | -3.736E-04 | 9.804E-06 | -7.118E-07 | -5.323E-08 | 0 | 0 | 0 |
| 15 | -0.0000000001777 | -2.345E-03 | 8.789E-05 | -8.009E-06 | 2.916E-07 | -4.676E-09 | 3.446E-11 | -9.581E-14 |
| 16 | -6.509 | -2.507E-03 | 2.378E-04 | -1.752E-05 | 5.855E-07 | -9.714E-09 | 7.901E-11 | -2.521E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.68 | mm | 0.00672 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
