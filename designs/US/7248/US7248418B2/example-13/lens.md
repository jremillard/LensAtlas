# Zoom lens, 6 elements, 5.97 to 10.97 mm, f/3.5 to 5.81

- lens: US7248418B2/example-13
- source: US7248418B2
- example: Example 13, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.97 to 10.97
- f_number: 3.5 to 5.81
- half_field_deg: 26.65 to 15.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 6 elements and 6 aspheric surfaces. The focal length is 5.97 to 10.97 mm
at f/3.5 to 5.81, with a half field of 26.65 to 15.3 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 5.97 | 3.5 | 26.65 | 4.36 | 2.58 | 1 | 0.609334 |
| 2 | 8.6 | not given | not given | 2.42 | 1.1 | 4.43 | 0.587569 |
| 3 | 10.97 | 5.81 | 15.3 | 0.48 | 0.47 | 6.99 | 0.619823 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 209.202 | 0.7 | 1.696797 / 55.5 | element 1 |
| 2 | 5.287 | 3.5 | air |  |
| 3 | 9.454 | 1.8 | 1.49171 / 57.4 | element 2 |
| 4 | -100.183 | d4 | air | asphere |
| 5 | infinity | 0.7 | air | stop |
| 6 | 10.729 | 1.7 | 1.49171 / 57.4 | element 3, asphere |
| 7 | -6.37 | 0.15 | air | asphere |
| 8 | 14.561 | 3.76 | 1.84666 / 23.8 | element 4 |
| 9 | 3.803 | 0.4 | air |  |
| 10 | 4.806 | 1.8 | 1.49171 / 57.4 | element 5 |
| 11 | -5.655 | d11 | air | asphere |
| 12 | -348.275 | 0.8 | 1.583126 / 59.4 | element 6, asphere |
| 13 | 4.505 | d13 | air | asphere |
| 14 | infinity | 0.6 | 1.51633 / 64.1 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -1925.85 | -4.32227E-04 | 9.20184E-05 | -1.02091E-05 | 8.78649E-07 |
| 6 | -24.7387 | -7.74285E-04 | -2.21213E-04 | 3.51954E-05 | -8.81065E-06 |
| 7 | -2.6821 | -2.63207E-03 | -9.83717E-05 | 3.02356E-05 | -5.93077E-06 |
| 11 | 4.99059 | 4.83772E-03 | 1.02007E-04 | -9.44702E-05 | 2.939E-05 |
| 12 | 26852.1 | -5.91408E-04 | -1.15506E-04 | -1.03795E-04 | -9.30555E-06 |
| 13 | 1.98556 | -4.57464E-03 | -3.9236E-05 | -9.4259E-05 | -1.31748E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.97 | mm | 0.0239 | printed | lens table of Example 13 in text.md |
| f_2 | focal length | position 2 | 8.6 | mm | 0.051 | printed | lens table of Example 13 in text.md |
| f_3 | focal length | position 3 | 10.97 | mm | 0.0439 | printed | lens table of Example 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
