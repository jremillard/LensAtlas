# Zoom lens, 10 elements, 15.45 to 44.45 mm, f/3.61 to 6.44

- lens: US10175464B2/embodiment-3
- source: US10175464B2
- example: Numerical Embodiment 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.45 to 44.45
- f_number: 3.61 to 6.44
- half_field_deg: 41.48 to 17.08
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 10 elements and 6 aspheric surfaces. The focal length is 15.45 to 44.45
mm at f/3.61 to 6.44, with a half field of 41.48 to 17.08 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 15.45 | 3.61 | 41.48 | 24.71 | 2.17 | 5.77 | 3.42 | 0.58 |
| 2 | 30 | 4.94 | 24.48 | 6.35 | 3.59 | 4.35 | 14.96 | 0.85 |
| 3 | 44.45 | 6.44 | 17.08 | 1 | 4.02 | 3.92 | 28.35 | 0.38 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.66 | 1.5 | 1.83481 / 42.7 | element 1 |
| 2 | 12.02 | 7.25 | air |  |
| 3 | 356.245 | 2.24 | 1.52996 / 55.8 | element 2, asphere |
| 4 | 62.303 | 0.2 | air | asphere |
| 5 | 39.436 | 1.96 | 1.92286 / 18.9 | element 3 |
| 6 | 92.76 | d6 | air |  |
| 7 | 239.354 | 1.45 | 1.48749 / 70.2 | element 4 |
| 8 | -46.805 | 1 | air |  |
| 9 | 12.924 | 3.21 | 1.804 / 46.6 | element 5 |
| 10 | -74.515 | 0.93 | 1.85478 / 24.8 | element 6 |
| 11 | 25.021 | 1.13 | air |  |
| 12 | infinity | 2.27 | air | stop |
| 13 | 69.188 | 1.73 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -27.187 | d14 | air | asphere |
| 15 | 80.475 | 0.7 | 1.90043 / 37.4 | element 8 |
| 16 | 16.603 | d16 | air |  |
| 17 | -41.245 | 1.3 | 1.58313 / 59.4 | element 9, asphere |
| 18 | -79.989 | d18 | air | asphere |
| 19 | -154.971 | 4.58 | 1.497 / 81.5 | element 10 |
| 20 | -25.142 | d20 | air |  |
| 21 | infinity | 10.91 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -2.1836E-05 | -3.67913E-07 | 6.03358E-09 | -2.42983E-11 | -9.24215E-14 |
| 4 | 0 | -5.40024E-05 | -5.34986E-07 | 9.19977E-09 | -7.4316E-11 | 1.1423E-13 |
| 13 | 0 | -1.03297E-04 | 2.10649E-06 | 6.16689E-08 | 6.8057E-10 | 0 |
| 14 | 0 | 4.90187E-05 | 4.36912E-06 | -1.96236E-08 | 2.4963E-09 | 0 |
| 17 | 0 | 1.70959E-04 | 6.83812E-06 | -5.07245E-07 | 1.27632E-08 | -1.2512E-10 |
| 18 | 0 | 2.09858E-04 | 5.03379E-06 | -3.3504E-07 | 7.23831E-09 | -6.01713E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.45 | mm | 0.0618 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power | position 1 | 11.49 | mm | 0.046 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 30 | mm | 0.12 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power | position 2 | 11.76 | mm | 0.047 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 44.45 | mm | 0.178 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power | position 3 | 11.29 | mm | 0.0452 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
