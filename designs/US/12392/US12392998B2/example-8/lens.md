# Wide-angle lens, 4 elements, 0.192 mm, f/2.8

- lens: US12392998B2/example-8
- source: US12392998B2
- example: Numerical Example 8, TABLE-US-00008 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.192
- f_number: 2.8
- half_field_deg: 58.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup
apparatus". It has 4 elements and 4 aspheric surfaces. The focal length is 0.192 mm at f/2.8, with a
half field of 58.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 58.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | 1.5168 / 64.2 |  |
| 2 | infinity | 0.037 | 1.511 / 57 | element 1 |
| 3 | 0.1023 | 0.102 | air | asphere |
| 4 | 0.1921 | 0.089 | 1.59 / 31 | element 2, asphere |
| 5 | -0.2114 | 0.04 | 1.511 / 57 | element 3, asphere |
| 6 | infinity | 0.102 | 1.5168 / 64.2 |  |
| 7 | infinity | 0.102 | 1.5168 / 64.2 | stop |
| 8 | infinity | 0.07 | 1.511 / 57 | element 4 |
| 9 | -0.1525 | 0.009 | air | asphere |
| 10 | infinity | 0.1 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 12 | infinity | 0.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -1.91221 | 5.30807E+01 | -1.86119E+03 | -6.7815E+04 | 5.22275E+06 | -7.90975E+07 |
| 4 | -7.86472 | 7.69781E+01 | -5.49069E+03 | 9.12301E+03 | 1.44189E+07 | -3.17442E+08 |
| 5 | -14.2474 | -8.94822E+01 | -1.80683E+04 | 4.54821E+06 | -3.29958E+08 | 9.43633E+09 |
| 9 | 0.285911 | 8.39157E+01 | -5.66271E+03 | 1.14875E+06 | -7.76388E+07 | 2.37854E+09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.192 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 58.6 deg | 0.28 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
