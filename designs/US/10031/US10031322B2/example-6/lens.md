# Zoom lens, 6 elements, 5.38 to 13.45 mm, f/3.04 to 4.56

- lens: US10031322B2/example-6
- source: US10031322B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.38 to 13.45
- f_number: 3.04 to 4.56
- half_field_deg: 32.9 to 14.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Electronic image pickup system". It has 6
elements and 3 aspheric surfaces. The focal length is 5.38 to 13.45 mm at f/3.04 to 4.56, with a
half field of 32.9 to 14.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 5.38001 | 3.0358 | 32.9 | 11.53527 | 2.10162 | 3.9682 | 1.75491 |
| 2 | 8.50001 | 3.8702 | 21.9 | 6.1529 | 2.49863 | 9.09478 | 1.61369 |
| 3 | 13.45001 | 4.5606 | 14.2 | 0.5 | 3.6843 | 10.56416 | 4.61155 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.3427 | 2 | 1.84666 / 23.78 | element 1 |
| 2 | -115.4656 | 0.4 | air |  |
| 3 | -52.5304 | 1 | 1.6935 / 53.21 | element 2, asphere |
| 4 | 5.8428 | 1.8 | air |  |
| 5 | infinity | 4 | 1.56883 / 56.36 |  |
| 6 | infinity | 3.8 | 1.56883 / 56.36 |  |
| 7 | infinity | d7 | air |  |
| 8 | infinity | 0.6 | air | stop |
| 9 | 8.0295 | 2.8 | 1.6935 / 53.21 | element 3, asphere |
| 10 | -5.9145 | 0.8 | 1.8044 / 39.59 | element 4 |
| 11 | -12.364 | d11 | air |  |
| 12 | 26.8805 | 0.8 | 1.84666 / 23.78 | element 5 |
| 13 | 7.1849 | d13 | air | asphere |
| 14 | 10.7803 | 3.1 | 1.48749 / 70.23 | element 6 |
| 15 | -52.9481 | d15 | air |  |
| 16 | infinity | 1.5 | 1.51633 / 64.14 |  |
| 17 | infinity | 1.44 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.8 | air |  |
| 19 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 20 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.6048E-04 | -3.2365E-06 | 2.2913E-08 | 0 |
| 9 | 0 | -3.0615E-04 | -2.033E-06 | -1.0403E-07 | 0 |
| 13 | -3.5241 | 1.8328E-03 | -1.6164E-05 | 3.5495E-06 | -1.241E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.38001 | mm | 0.0215 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 8.50001 | mm | 0.034 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 13.45001 | mm | 0.0538 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
