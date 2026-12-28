# Zoom lens, 14 elements, 6.5 to 95 mm, f/3 to 3.5

- lens: US10209496B2/example-2
- source: US10209496B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.5 to 95
- f_number: 3 to 3.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 14 elements and 2 aspheric surfaces. The focal length is 6.5 to 95 mm at
f/3 to 3.5. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d13 | d14 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 6.5 | 3 | not given | 0.89 | 35.93 | 13.22 | 6.68 |
| 2 | 24.8 | 3.25 | not given | 23.35 | 13.48 | 7.06 | 12.84 |
| 3 | 95 | 3.5 | not given | 36.39 | 0.43 | 0.17 | 19.74 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.96 | 1.6 | 1.801 / 35 | element 1 |
| 2 | 39.52 | 5.22 | 1.439 / 94.9 | element 2 |
| 3 | -160.57 | 0.15 | air |  |
| 4 | 33.18 | 6.44 | 1.497 / 81.5 | element 3 |
| 5 | -78.57 | 1 | 1.487 / 70.2 | element 4 |
| 6 | 79.91 | d6 | air |  |
| 7 | 901.89 | 0.75 | 1.883 / 40.8 | element 5 |
| 8 | 11.99 | 4.31 | air |  |
| 9 | -14.02 | 0.75 | 1.497 / 81.5 | element 6 |
| 10 | 14.98 | 3.26 | 1.804 / 39.6 | element 7 |
| 11 | -14.98 | 0.42 | air |  |
| 12 | -12.45 | 0.5 | 1.497 / 81.5 | element 8 |
| 13 | 58.33 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 15.88 | 1.8 | 1.583 / 59.4 | element 9, asphere |
| 16 | 14.7 | 0.15 | air | asphere |
| 17 | 11.56 | 4.87 | 1.497 / 81.5 | element 10 |
| 18 | -17.03 | 0.32 | air |  |
| 19 | -491.32 | 1 | 1.583 / 59.4 | element 11 |
| 20 | 6.37 | 4.17 | 1.497 / 81.5 | element 12 |
| 21 | 38.61 | 2 | air |  |
| 22 | 58.1 | 2.02 | 1.497 / 81.5 | element 13 |
| 23 | -10.99 | 0.6 | 1.834 / 37.2 | element 14 |
| 24 | -23.37 | d24 | air |  |
| 25 | infinity | 8 | 1.516 / 64.1 |  |
| 26 | infinity | 3.95 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 0 | -4.45E-05 | -2.95E-06 | -5.59E-09 | 4.52E-10 |
| 16 | 0 | 5.95E-05 | -2.53E-06 | -9.19E-09 | 7.29E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.5 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 24.8 | mm | 0.0992 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 95 | mm | 0.38 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Image height 3 mm at position 1: no field angle is given for it.
- Image height 3 mm at position 2: no field angle is given for it.
- Image height 3 mm at position 3: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses, aspheric terms.
