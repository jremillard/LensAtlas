# Zoom lens, 6 elements, 14.5 to 36.25 mm, f/3.9 to 6.2

- lens: US10185131B2/example-13
- source: US10185131B2
- example: Example 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.5 to 36.25
- f_number: 3.9 to 6.2
- half_field_deg: 41.91 to 16.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and lens barrel and image pickup
apparatus using the same". It has 6 elements and 7 aspheric surfaces. The focal length is 14.5 to
36.25 mm at f/3.9 to 6.2, with a half field of 41.91 to 16.95 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 14.5 | 3.9 | 41.905 | 19.34 | 12.97 | 2 |
| 2 | 23.03 | 4.8 | 26.04 | 7.5 | 11.64 | 8.72 |
| 3 | 36.25 | 6.2 | 16.95 | 0.78 | 9.2 | 20.73 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 611.551 | 1 | 1.76802 / 49.24 | element 1, asphere |
| 2 | 13.1 | 6.59 | air | asphere |
| 3 | 17 | 2 | 2.00069 / 25.46 | element 2 |
| 4 | 23.343 | d4 | air |  |
| 5 | 15.056 | 5.08 | 1.55332 / 71.68 | element 3, asphere |
| 6 | 219.586 | 0.92 | air | asphere |
| 7 | infinity | 0.7 | air | stop |
| 8 | 24.013 | 0.8 | 1.90366 / 31.32 | element 4 |
| 9 | 10.356 | 4.96 | 1.59201 / 67.02 | element 5 |
| 10 | -32.348 | d10 | air | asphere |
| 11 | 139.17 | 3.07 | 1.61881 / 63.85 | element 6, asphere |
| 12 | 19.706 | d12 | air | asphere |
| 13 | infinity | 3.5 | 1.51633 / 64.14 |  |
| 14 | infinity | 2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 3.16538E-06 | 0 | 0 |
| 2 | 0 | -1.23207E-05 | 1.18638E-07 | -1.2E-09 |
| 5 | 0 | -5.96405E-05 | -3.71724E-07 | 0 |
| 6 | 0 | -4.0713E-06 | -1.06665E-07 | -3.99991E-09 |
| 10 | 0 | -1.86001E-05 | 0 | 0 |
| 11 | -50 | -4.34806E-04 | -4.8673E-07 | 7.5967E-09 |
| 12 | 0 | -3.5147E-04 | 1.30497E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.5 | mm | 0.058 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.905 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 23.03 | mm | 0.0921 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 36.25 | mm | 0.145 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
