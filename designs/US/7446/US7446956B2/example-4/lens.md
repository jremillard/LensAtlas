# Zoom lens, 7 elements, 4.81 to 16.5 mm, f/2.92 to 5.67

- lens: US7446956B2/example-4
- source: US7446956B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.81 to 16.5
- f_number: 2.92 to 5.67
- half_field_deg: 38.7 to 12.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, imaging apparatus and method for
varying focal length". It has 7 elements and 4 aspheric surfaces. The focal length is 4.81 to 16.5
mm at f/2.92 to 5.67, with a half field of 38.7 to 12.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 4.81 | 2.92 | 38.7 | 15.99055 | 5.19942 | 0.52497 |
| 2 | 8.8 | not given | not given | 7.0129 | 10.17688 | 0.524859 |
| 3 | 16.5 | 5.67 | 12.3 | 1.96231 | 19.78252 | 0.524437 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58 | 1.1 | 1.8208 / 42.71 | element 1 |
| 2 | 4.6965 | 2.45 | air | asphere |
| 3 | 10.8719 | 1.75 | 1.9068 / 21.15 | element 2, asphere |
| 4 | 28.4117 | d4 | air |  |
| 5 | infinity | 0.4 | air | stop |
| 6 | 5.8878 | 1.6 | 1.6935 / 53.22 | element 3, asphere |
| 7 | 177.6627 | 0.3 | air |  |
| 8 | 9.8962 | 1.75 | 1.816 / 46.63 | element 4 |
| 9 | -11.1646 | 0.6 | 1.90366 / 31.31 | element 5 |
| 10 | 4.3404 | 0.7 | air |  |
| 11 | 11.7963 | 1.3 | 1.60738 / 56.71 | element 6 |
| 12 | -28.0907 | d12 | air |  |
| 13 | 9.7 | 1.7 | 1.49782 / 82.56 | element 7, asphere |
| 14 | 49.4505 | 3.00784 | air |  |
| 15 | infinity | 0.5 | 1.5168 / 64.12 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.85 | 1.9105E-04 | 5.5418E-06 | -1.6035E-07 | 2.3279E-09 |
| 3 | 0.83 | -3.1485E-05 | 0 | 0 | 0 |
| 6 | -0.577 | 1.4738E-05 | 0 | 0 | 0 |
| 13 | 0.5525 | -9.6634E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.81 | mm | 0.0192 | printed | lens table of Example 4 in text.md |
| ih_1 | image height of the chief ray, magnitude | 38.7 deg, position 1 | 3.6 | mm | 0.072 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 8.8 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 16.5 | mm | 0.066 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
