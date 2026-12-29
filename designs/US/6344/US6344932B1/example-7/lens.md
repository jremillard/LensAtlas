# Zoom lens, 11 elements, 1 to 11.74 mm, f/1.65 to 2.77

- lens: US6344932B1/example-7
- source: US6344932B1
- example: Example 7, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 11.74
- f_number: 1.65 to 2.77
- half_field_deg: 28.25 to 2.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 11 elements and 3 aspheric surfaces. The focal length is 1 to 11.74 mm at f/1.65 to
2.77, with a half field of 28.25 to 2.6 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 28.25 | 0.12 | 3 | 1.87 | 1.19 | 0.1682856 |
| 2 | 5.9 | not given | not given | 2.35 | 0.77 | 1.12 | 1.94 | 0.1661887 |
| 3 | 11.74 | 2.77 | 2.6 | 2.78 | 0.34 | 2.3 | 0.77 | 0.1399264 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.872 | 0.24 | 1.84666 / 23.8 | element 1 |
| 2 | 4.028 | 1.24 | 1.696797 / 55.5 | element 2 |
| 3 | -35.697 | 0.04 | air |  |
| 4 | 3.098 | 0.66 | 1.603112 / 60.6 | element 3 |
| 5 | 7.132 | d5 | air |  |
| 6 | 8.217 | 0.12 | 1.882997 / 40.8 | element 4 |
| 7 | 1.051 | 0.56 | air |  |
| 8 | -1.339 | 0.28 | 1.66532 / 55.4 | element 5, asphere |
| 9 | 2.521 | 0.32 | 1.84666 / 23.8 | element 6 |
| 10 | -7.693 | d10 | air |  |
| 11 | infinity | 0.19 | air | stop |
| 12 | 2.526 | 0.12 | 1.84666 / 23.8 | element 7 |
| 13 | 2.151 | 0.78 | 1.58313 / 59.4 | element 8 |
| 14 | -3.551 | 0.04 | air | asphere |
| 15 | 3.414 | 0.13 | 1.84666 / 23.8 | element 9 |
| 16 | 2.834 | d16 | air |  |
| 17 | 2.834 | 0.12 | 1.84666 / 23.8 | element 10 |
| 18 | 1.464 | 0.71 | 1.58313 / 59.4 | element 11 |
| 19 | -4.123 | d19 | air | asphere |
| 20 | infinity | 0.71 | 1.51633 / 64.1 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | -1.57869 | -3.77645E-02 | -5.4659E-01 | 3.47725E+00 | -9.37223E+00 | 8.7093E+00 |
| 14 | -0.584644 | 2.68981E-02 | -3.59923E-03 | 2.63347E-03 | -7.3364E-04 | 0 |
| 19 | -56.2967 | -8.23978E-02 | 5.17042E-02 | 3.06629E-02 | -7.68289E-02 | 4.0046E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 5.9 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 11.74 | mm | 0.047 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 11.8204). The
  printed spaces are rounded, and the values change quickly with them.
