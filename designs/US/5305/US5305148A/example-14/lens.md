# Zoom lens, 4 elements, 39.33 to 67.8 mm, f/5.8 to 9.7

- lens: US5305148A/example-14
- source: US5305148A
- example: Example 14, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.33 to 67.8
- f_number: 5.8 to 9.7
- half_field_deg: 28.8 to 17.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact varifocal lens". It has 4 elements
and 4 aspheric surfaces. The focal length is 39.33 to 67.8 mm at f/5.8 to 9.7, with a half field of
28.8 to 17.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d7 | d9 |
|---|---|---|---|---|---|---|
| 1 | 39.33 | 5.8 | 28.8 | 12.5 | 16.57 | 10.031594 |
| 2 | 49.23 | not given | not given | 11.74 | 12.15 | 20.083109 |
| 3 | 67.8 | 9.7 | 17.7 | 9.67 | 7.63 | 37.755572 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -51.31 | 1.2 | 1.69895 / 30.1 | element 1, asphere |
| 2 | -384.19 | d2 | air |  |
| 3 | 30.19 | 4 | 1.497 / 81.6 | element 2 |
| 4 | -28.23 | 1.09 | air |  |
| 5 | infinity | 7.73 | air | stop |
| 6 | -83.82 | 3 | 1.49171 / 57.4 | element 3 |
| 7 | -34.7 | d7 | air | asphere |
| 8 | -42.4 | 2 | 1.7859 / 44.2 | element 4, asphere |
| 9 | 59.99 | d9 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -2.079E-05 | -2.835E-08 | -4.861E-11 |
| 7 | 0 | 2.627E-05 | 9.85E-08 | 3.187E-10 |
| 8 | 0 | 2.672E-05 | 1.021E-07 | 3.187E-10 |
| 9 | 0 | 2.704E-05 | 9.656E-08 | 4.303E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.33 | mm | 0.157 | printed | lens table of Example 14 in text.md |
| f_2 | focal length | position 2 | 49.23 | mm | 0.197 | printed | lens table of Example 14 in text.md |
| f_3 | focal length | position 3 | 67.8 | mm | 0.271 | printed | lens table of Example 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
