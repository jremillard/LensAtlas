# Zoom lens, 4 elements, 5.91 to 17.268 mm, f/3.26 to 5.68

- lens: US7403341B2/data-14
- source: US7403341B2
- example: Numerical Data 14, TABLE-US-00041 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.91 to 17.268
- f_number: 3.26 to 5.68
- half_field_deg: 1.63
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 4 elements and 3 aspheric surfaces. The focal length is 5.91 to
17.268 mm at f/3.26 to 5.68, with a half field of 1.63 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 |
|---|---|---|---|---|---|
| 1 | 5.91 | 3.26 | 1.63 | 11.08 | 8.36 |
| 2 | 11.87 | 4.53 | 1.63 | 3.78 | 13.3 |
| 3 | 17.268 | 5.68 | 1.63 | 1.51 | 17.8 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 289.049 | 1.24 | 1.7432 / 49.34 | element 1 |
| 2 | 4.272 | 1.35 | air | asphere |
| 3 | 6.53 | 1.67 | 2.0033 / 28.27 | element 2 |
| 4 | 10.551 | d4 | air |  |
| 5 | infinity | -0.5 | air |  |
| 6 | 4.042 | 3.55 | 1.497 / 81.61 | element 3, asphere |
| 7 | -6.969 | 1.11 | 1.58393 / 30.21 | element 4 |
| 8 | -75.231 | d8 | air | asphere |
| 9 | infinity | 0.76 | 1.54771 / 62.84 |  |
| 10 | infinity | 0.5 | air |  |
| 11 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 12 | infinity | 0.39 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.801 | 7.68306E-04 | -8.82529E-06 | 2.19613E-06 | -6.85302E-08 | 0 |
| 6 | 0.047 | -5.30379E-04 | 2.1854E-04 | -7.99714E-05 | 1.27635E-05 | -7.63108E-07 |
| 8 | 0 | 3.00085E-03 | 4.82212E-04 | -1.36755E-04 | 3.92413E-05 | -3.28147E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.91 | mm | 0.0236 | printed | TABLE-US-00041 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 1.63 deg, position 1 | 4 | mm | 0.08 | printed | TABLE-US-00041 or the text next to it |
| f_2 | focal length | position 2 | 11.87 | mm | 0.0475 | printed | TABLE-US-00041 or the text next to it |
| f_3 | focal length | position 3 | 17.268 | mm | 0.0691 | printed | TABLE-US-00041 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
