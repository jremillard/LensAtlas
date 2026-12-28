# Wide-angle lens, 10 elements, 4.2 mm, f/1.61

- lens: US9726867B2/example-7
- source: US9726867B2
- example: Example 7, TABLE-US-00025 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.2
- f_number: 1.61
- half_field_deg: 63.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Variable magnification optical system and
imaging apparatus". It has 10 elements and 2 aspheric surfaces. The focal length is 4.2 mm at
f/1.61, with a half field of 63.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 63.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.9687 | 1.229 | 1.58313 / 59.38 | element 1 |
| 2 | 13.4591 | 6.0686 | air |  |
| 3 | 722.4131 | 1.3505 | 1.62041 / 60.29 | element 2 |
| 4 | 11.5685 | 9.7521 | air |  |
| 5 | -65.7864 | 3.6924 | 1.59522 / 67.74 | element 3 |
| 6 | 14.1419 | 3.9692 | 1.7495 / 35.28 | element 4 |
| 7 | -35.3875 | 0.2498 | air |  |
| 8 | -26.0952 | 0.7999 | 1.717 / 47.92 | element 5 |
| 9 | 259.3302 | 12.7445 | air |  |
| 10 | infinity | 8.9406 | air | stop |
| 11 | 13.0008 | 3.3275 | 1.497 / 81.61 | element 6, asphere |
| 12 | -100.8438 | 0.4467 | air | asphere |
| 13 | 342.5252 | 0.71 | 1.48749 / 70.23 | element 7 |
| 14 | 8.9242 | 5.7528 | 1.497 / 81.54 | element 8 |
| 15 | -16.9831 | 0.0998 | air |  |
| 16 | 17.9964 | 1.2605 | 1.95375 / 32.32 | element 9 |
| 17 | 7.7504 | 5 | 1.497 / 81.54 | element 10 |
| 18 | -171.9245 | 7.1084 | air |  |
| 19 | infinity | 1 | 1.51633 / 64.14 |  |
| 20 | infinity | 5.2057 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 11 | 0.5039929 | -9.7714535E-05 | -4.5858523E-05 | 1.7394086E-05 | -3.7782702E-06 | 2.5535682E-07 | 1.5140957E-08 | -2.727E-09 |
| 12 | -21.416161 | 8.6235246E-05 | -3.0804343E-05 | 9.0554906E-06 | -1.8673177E-06 | 1.5269216E-07 | -3.1994722E-09 | -6.3854889E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.2 | mm | 0.051 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
