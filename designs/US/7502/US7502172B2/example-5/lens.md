# Zoom lens, 7 elements, 6.6 to 18.6 mm, f/3.3 to 6

- lens: US7502172B2/example-5
- source: US7502172B2
- example: Example 5, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.6 to 18.6
- f_number: 3.3 to 6
- half_field_deg: 31.55 to 11.18
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom optical system and image taking apparatus
using the same". It has 7 elements and 5 aspheric surfaces. The focal length is 6.6 to 18.6 mm at
f/3.3 to 6, with a half field of 31.55 to 11.18 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 6.6 | 3.3 | 31.555 | 13.06 | 2.77 | 2.49 |
| 2 | 10.9 | 4.3 | 18.54 | 6.49 | 6.6 | 2.36 |
| 3 | 18.6 | 6 | 11.18 | 2.09 | 12.69 | 2.67 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.49 | 0.9 | 1.497 / 81.54 | element 1, asphere |
| 2 | 17.47 | d2 | air | asphere |
| 3 | 5.89 | 1.31 | 1.8061 / 40.92 | element 2, asphere |
| 4 | -48.57 | 0.1 | air |  |
| 5 | infinity | 0.38 | air | stop |
| 6 | 7.66 | 1.47 | 1.8061 / 40.92 | element 3 |
| 7 | -12.35 | 0.01 | 1.56384 / 60.67 | element 4 |
| 8 | -12.35 | 0.6 | 1.80518 / 25.42 | element 5 |
| 9 | 3.3 | d9 | air |  |
| 10 | 40.76 | 2.22 | 1.52542 / 55.78 | element 6 |
| 11 | -10.8 | d11 | air | asphere |
| 12 | -34.89 | 0.9 | 1.52542 / 55.78 | element 7 |
| 13 | -11.57 | 0.25 | air | asphere |
| 14 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 15 | infinity | 0.23 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 6.2713 | 4.6281E-04 | 7.966E-06 | -5.0117E-07 | 1.1488E-08 |
| 2 | -14.3023 | 4.3131E-04 | 2.0709E-05 | -1.5374E-06 | 2.6027E-08 |
| 3 | -2.293 | 8.4979E-04 | -6.242E-05 | 6.2228E-06 | 0 |
| 11 | -13.6395 | -7.9925E-04 | -2.1441E-05 | 1.4054E-06 | -2.0937E-08 |
| 13 | 2.6268 | 1.1029E-03 | 8.6287E-05 | -2.4783E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.6 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 10.9 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 18.6 | mm | 0.0744 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
