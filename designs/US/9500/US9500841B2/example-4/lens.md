# Zoom lens, 8 elements, 4.75 to 22.85 mm

- lens: US9500841B2/example-4
- source: US9500841B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.75 to 22.85
- f_number: not given
- half_field_deg: 19.57 to 9.16
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens, and imaging apparatus incorporating
the same". It has 8 elements and 5 aspheric surfaces. The focal length is 4.75 to 22.85 mm, with a
half field of 19.57 to 9.16 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 4.75 | not given | not given | 19.33 | 3.35 | 3.33 | 1.46 |
| 2 | 10.43 | not given | 19.57 | 10.19 | 1.5 | 14.99 | 0.79 |
| 3 | 22.85 | not given | 9.16 | 1 | 5.27 | 20.9 | 0.3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -44.931 | 0.74 | 1.7432 / 49.34 | element 1, asphere |
| 2 | 6.789 | 2.21 | air | asphere |
| 3 | infinity | 7.5 | 1.816 / 46.62 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 17.887 | 1.05 | 1.92286 / 18.9 | element 2 |
| 6 | 29.293 | d6 | air |  |
| 7 | infinity | 0.3 | air | stop |
| 8 | 7.585 | 2.5 | 1.497 / 81.61 | element 3, asphere |
| 9 | -14.67 | 0.2 | air | asphere |
| 10 | 7.733 | 2.26 | 1.51633 / 64.14 | element 4 |
| 11 | -20.202 | 0.77 | 1.883 / 40.76 | element 5 |
| 12 | 6.32 | 0.82 | air |  |
| 13 | 27.689 | 1.44 | 1.497 / 81.61 | element 6 |
| 14 | -10.508 | d14 | air |  |
| 15 | 46.223 | 0.5 | 1.51633 / 64.14 | element 7 |
| 16 | 7.607 | d16 | air |  |
| 17 | -28.813 | 1.37 | 1.58313 / 59.38 | element 8 |
| 18 | -6.5 | d18 | air | asphere |
| 19 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A16 | A18 |
|---|---|---|---|---|---|---|
| 1 | 0 | -4.97443E-05 | 7.97258E-07 | 0 | 0 | 0 |
| 2 | 0 | -4.55525E-04 | 6.18182E-07 | -1.38791E-07 | 0 | 0 |
| 8 | 0 | -2.29544E-04 | -2.4283E-06 | 1.04452E-07 | 0 | 0 |
| 9 | 0 | 2.77927E-04 | -2.4869E-06 | 1.46426E-07 | 0 | 0 |
| 18 | -4.937 | 4.57419E-04 | -1.51141E-05 | 0 | 3.33E+00 | 1.46E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.75 | mm | 0.019 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 10.43 | mm | 0.0417 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 22.85 | mm | 0.0914 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
