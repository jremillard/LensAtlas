# Zoom lens, 14 elements, 5 to 48.02 mm, f/3.98 to 6.81

- lens: US8526116B2/example-9
- source: US8526116B2
- example: Example 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 48.02
- f_number: 3.98 to 6.81
- half_field_deg: 39.92 to 4.68
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens with bent optical path and image
pickup apparatus using the same". It has 14 elements and 9 aspheric surfaces. The focal length is 5
to 48.02 mm at f/3.98 to 6.81, with a half field of 39.92 to 4.68 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d14 | d15 | d23 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5 | 3.98 | 39.92 | 0.5 | 13.89 | 5.98 | 7.79 | 1.41 |
| 2 | 14.53 | 5.82 | 14.95 | 7.11 | 7.28 | 2.21 | 9.48 | 3.48 |
| 3 | 48.02 | 6.81 | 4.685 | 13.62 | 0.78 | 0.93 | 2.94 | 11.31 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -42.638 | 0.6 | 1.91082 / 35.25 | element 1 |
| 2 | 23.736 | 1.4 | air |  |
| 3 | infinity | 12.5 | 1.90366 / 31.32 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 38.203 | 2.57 | 1.4971 / 81.56 | element 2, asphere |
| 6 | -16.866 | 0.2 | air | asphere |
| 7 | 12.908 | 2.21 | 1.497 / 81.61 | element 3 |
| 8 | -1558.552 | d8 | air |  |
| 9 | 47.442 | 0.45 | 1.8061 / 40.88 | element 4, asphere |
| 10 | 4.181 | 2.61 | air | asphere |
| 11 | -8.399 | 0.4 | 1.7725 / 49.6 | element 5 |
| 12 | -21.851 | 0.2 | air |  |
| 13 | 20.463 | 1.29 | 1.92286 / 20.88 | element 6 |
| 14 | -30.822 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 6.74 | 2.05 | 1.58313 / 59.38 | element 7, asphere |
| 17 | 30.234 | 0.2 | air | asphere |
| 18 | 10.498 | 2.24 | 1.53172 / 48.84 | element 8 |
| 19 | -7.277 | 0.4 | 1.762 / 40.1 | element 9 |
| 20 | 65.229 | 0.91 | air |  |
| 21 | 19.523 | 0.4 | 1.91082 / 35.25 | element 10 |
| 22 | 5.069 | 2.49 | 1.4971 / 81.56 | element 11 |
| 23 | -12.738 | d23 | air | asphere |
| 24 | -17.039 | 1.01 | 1.59551 / 39.24 | element 12 |
| 25 | -8.122 | 0.4 | 1.883 / 40.76 | element 13 |
| 26 | 40.52 | d26 | air |  |
| 27 | 27.007 | 2.08 | 1.53071 / 55.69 | element 14, asphere |
| 28 | -14.348 | 0.6 | air | asphere |
| 29 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 30 | infinity | 0.4 | air |  |
| 31 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 32 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -5.10488E-05 | -2.00093E-07 | 1.93559E-09 |
| 6 | 0 | 1.13214E-06 | -2.28173E-07 | 1.02834E-09 |
| 9 | 0 | -4.28804E-04 | -9.29076E-06 | 5.13867E-07 |
| 10 | 0 | -1.38831E-03 | -4.732E-05 | -4.07096E-06 |
| 16 | 0 | -5.66901E-05 | -4.99021E-06 | 2.53365E-07 |
| 17 | 0 | 9.78066E-07 | -9.59051E-06 | 2.306E-07 |
| 23 | 0 | 6.33623E-04 | 1.47846E-05 | 1.1088E-06 |
| 27 | 0 | -9.1788E-04 | 9.84765E-05 | -3.80817E-06 |
| 28 | 0 | -3.73708E-04 | 9.66563E-05 | -4.09629E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 14.53 | mm | 0.0581 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 48.02 | mm | 0.192 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
