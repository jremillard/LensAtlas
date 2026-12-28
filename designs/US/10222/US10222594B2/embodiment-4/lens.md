# Zoom lens, 19 elements, 15.28 to 130.97 mm, f/3.67 to 6.3

- lens: US10222594B2/embodiment-4
- source: US10222594B2
- example: Numerical Embodiment 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.28 to 130.97
- f_number: 3.67 to 6.3
- half_field_deg: 41.8 to 5.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 19 elements and 2 aspheric surfaces. The focal length is 15.28 to 130.97
mm at f/3.67 to 6.3, with a half field of 41.8 to 5.95 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d22 | d28 | d31 | d33 | d35 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 15.28 | 3.67 | 41.8 | 0.7 | 20.09 | 2.85 | 3.7 | 2.55 | 6.46 | 3.09 | 5.02 |
| 2 | 44.53 | 5.67 | 17.05 | 16.87 | 6.9 | 4.8 | 1.76 | 2.93 | 6.08 | 0.18 | 25 |
| 3 | 130.97 | 6.3 | 5.95 | 41.58 | 1.79 | 6.52 | 0.04 | 0.56 | 8.46 | 1.22 | 30.93 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.288 | 0.8 | 1.90366 / 31.3 | element 1 |
| 2 | 42.375 | 6.15 | 1.497 / 81.5 | element 2 |
| 3 | 449.226 | 0.15 | air |  |
| 4 | 44.172 | 5.03 | 1.60311 / 60.6 | element 3 |
| 5 | 268.446 | d5 | air |  |
| 6 | 95.003 | 0.8 | 1.8515 / 40.8 | element 4, asphere |
| 7 | 11.663 | 5.2 | air |  |
| 8 | -36.717 | 0.7 | 1.816 / 46.6 | element 5 |
| 9 | 29.723 | 0.15 | air |  |
| 10 | 27.029 | 4.49 | 1.85478 / 24.8 | element 6 |
| 11 | -22.072 | -0.14 | air |  |
| 12 | -21.609 | 0.65 | 1.83481 / 42.7 | element 7 |
| 13 | -290.245 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 18.501 | 1.61 | 1.56384 / 60.7 | element 8 |
| 16 | 143.057 | 0.51 | air |  |
| 17 | 14.062 | 0.9 | 2.001 / 29.1 | element 9 |
| 18 | 10.124 | 4.02 | 1.497 / 81.5 | element 10 |
| 19 | -354.111 | d19 | air |  |
| 20 | -28.966 | 1.69 | 1.90366 / 31.3 | element 11 |
| 21 | -13.305 | 0.5 | 1.6968 / 55.5 | element 12 |
| 22 | 38.632 | d22 | air |  |
| 23 | 23.532 | 3.07 | 1.58913 / 61.1 | element 13 |
| 24 | -24.593 | 0.8 | 1.84666 / 23.8 | element 14 |
| 25 | 508.567 | 0.76 | air |  |
| 26 | 17.126 | 2.93 | 1.58313 / 59.4 | element 15 |
| 27 | -84.305 | 0.17 | air | asphere |
| 28 | infinity | d28 | air |  |
| 29 | 95.836 | 1.63 | 1.76182 / 26.5 | element 16 |
| 30 | -1029.176 | 1.59 | 1.6968 / 55.5 | element 17 |
| 31 | 15.8 | d31 | air |  |
| 32 | -31.845 | 0.65 | 1.713 / 53.9 | element 18 |
| 33 | -76.964 | d33 | air |  |
| 34 | 27.717 | 3.5 | 1.48749 / 70.2 | element 19 |
| 35 | 232.654 | d35 | air |  |
| 36 | infinity | 1 | 1.544 / 60 |  |
| 37 | infinity | 2.07 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 4.58937E-06 | -1.95268E-08 | -3.41621E-11 | 2.63094E-13 |
| 27 | 0 | 1.27786E-04 | -1.34741E-07 | 1.49999E-09 | -1.87239E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.28 | mm | 0.0611 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.74 | mm | 0.031 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 44.53 | mm | 0.178 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 27.72 | mm | 0.111 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 130.97 | mm | 0.524 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 33.65 | mm | 0.135 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
