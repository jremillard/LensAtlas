# Zoom lens, 9 elements, 1 to 9.67 mm, f/1.66 to 2.64

- lens: US6344932B1/example-11
- source: US6344932B1
- example: Example 11, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.67
- f_number: 1.66 to 2.64
- half_field_deg: 27.8 to 3.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 9 elements and 4 aspheric surfaces. The focal length is 1 to 9.67 mm at f/1.66 to
2.64, with a half field of 27.8 to 3.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.66 | 27.8 | 0.14 | 2.81 | 1.16 | 0.61 | 0.744252 |
| 2 | 5.8 | not given | not given | 2.16 | 0.79 | 0.5 | 1.27 | 0.728156 |
| 3 | 9.67 | 2.64 | 3.1 | 2.54 | 0.41 | 1.31 | 0.46 | 0.727801 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.738 | 0.19 | 1.84666 / 23.8 | element 1 |
| 2 | 3.741 | 0.97 | 1.696797 / 55.5 | element 2 |
| 3 | -44.204 | 0.05 | air |  |
| 4 | 3.336 | 0.63 | 1.696797 / 55.5 | element 3 |
| 5 | 8.737 | d5 | air |  |
| 6 | 5.853 | 0.14 | 1.882997 / 40.8 | element 4 |
| 7 | 1.073 | 0.49 | air |  |
| 8 | -1.364 | 0.26 | 1.66532 / 55.4 | element 5, asphere |
| 9 | 1.484 | 0.39 | 1.84666 / 23.8 | element 6 |
| 10 | 92.521 | d10 | air |  |
| 11 | infinity | 0.22 | air | stop |
| 12 | 1.321 | 0.92 | 1.583126 / 59.4 | element 7, asphere |
| 13 | -5.445 | 0.04 | air | asphere |
| 14 | 2.001 | 0.15 | 1.92286 / 18.9 | element 8 |
| 15 | 1.161 | d15 | air |  |
| 16 | 1.979 | 0.5 | 1.51633 / 64.2 | element 9, asphere |
| 17 | -6.534 | d17 | air |  |
| 18 | infinity | 0.44 | 1.5168 / 64.2 |  |
| 19 | infinity | 0.18 | 1.55232 / 63.4 |  |
| 20 | infinity | 0.21 | 1.55671 / 58.6 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | -6.27485 | -2.63801E-01 | -1.39634E-01 | 8.33755E-01 | 1.04156E+00 | -4.78477E+00 |
| 12 | -1.63532 | 3.35578E-02 | 9.90614E-04 | -1.64167E-03 | 8.11602E-04 | 0 |
| 13 | 4.48405 | 1.7435E-02 | 1.00442E-02 | -1.0525E-02 | 4.04932E-03 | 0 |
| 16 | -10.8156 | 1.36681E-01 | -1.0267E-01 | -9.55943E-03 | 1.22717E-01 | -9.29676E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 5.8 | mm | 0.051 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 9.67 | mm | 0.0387 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
