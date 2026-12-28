# Zoom lens, 9 elements, 6.026 to 14.289 mm, f/2.77 to 4.53

- lens: US10031322B2/example-11
- source: US10031322B2
- example: Example 11, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.026 to 14.289
- f_number: 2.77 to 4.53
- half_field_deg: 31.2 to 14.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Electronic image pickup system". It has 9
elements and 3 aspheric surfaces. The focal length is 6.026 to 14.289 mm at f/2.77 to 4.53, with a
half field of 31.2 to 14.35 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d13 | d18 |
|---|---|---|---|---|---|---|
| 1 | 6.02622 | 2.7652 | 31.2 | 14.241 | 2.1 | 2.46549 |
| 2 | 9.31725 | 3.4888 | 21.4 | 6.97804 | 6.51339 | 5.31403 |
| 3 | 14.28897 | 4.5271 | 14.35 | 2.00694 | 5.34809 | 11.45279 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.9739 | 1.2 | 1.7725 / 49.6 | element 1 |
| 2 | 11.1642 | 2.9 | air |  |
| 3 | infinity | 6.5 | 1.7859 / 44.2 |  |
| 4 | infinity | 6 | 1.7859 / 44.2 |  |
| 5 | infinity | 0.3971 | air |  |
| 6 | 28 | 1.2 | 1.7433 / 49.33 | element 2 |
| 7 | 11.3578 | 0.3457 | air | asphere |
| 8 | 9.4845 | 1.7925 | 1.84666 / 23.78 | element 3 |
| 9 | 14.2959 | d9 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 47.8757 | 1.96 | 1.72916 / 54.68 | element 4 |
| 12 | -9.0806 | 0.7 | 1.72825 / 28.46 | element 5 |
| 13 | -25.4395 | d13 | air |  |
| 14 | 9.1761 | 1.95 | 1.7433 / 49.33 | element 6, asphere |
| 15 | 75.3616 | 0.8461 | air |  |
| 16 | 24.3002 | 3.8969 | 1.7433 / 49.33 | element 7 |
| 17 | infinity | 1 | 1.72825 / 28.46 | element 8 |
| 18 | 4.8249 | d18 | air |  |
| 19 | 49.5382 | 2.75 | 1.6935 / 53.2 | element 9 |
| 20 | -10.0407 | 0.8269 | air | asphere |
| 21 | infinity | 1.44 | 1.54771 / 62.84 |  |
| 22 | infinity | 0.8 | air |  |
| 23 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 24 | infinity | 1.0447 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 2.2504E-05 | 2.6875E-06 | -1.2962E-07 | 2.8718E-09 |
| 14 | 0 | -9.8664E-05 | 4.04E-06 | -4.4986E-07 | 1.3851E-08 |
| 20 | 0 | 5.3089E-04 | -1.6198E-05 | 4.4581E-07 | -4.908E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.02622 | mm | 0.0241 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 9.31725 | mm | 0.0373 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 14.28897 | mm | 0.0572 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
