# Zoom lens, 12 elements, 5.3 to 9.51 mm, f/3.5

- lens: US11194137B2/data-1
- source: US11194137B2
- example: Numerical Data 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 5.3 to 9.51
- f_number: 3.5
- half_field_deg: 90.5 to 91
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including same". It has 12 elements and 2 aspheric surfaces. The focal length is 5.3 to 9.51 mm at
f/3.5, with a half field of 90.5 to 91 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d15 | d17 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 5.3 | 3.5 | 90.5 | 14.45 | 0.9 | 5.18 | 11.09 |
| 2 | 9.51 | 3.5 | 91 | 1 | 2.3 | 3.78 | 16.77 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.058 | 1.7 | 1.76385 / 48.5 | element 1 |
| 2 | 9.802 | 11.16 | air |  |
| 3 | -181.057 | 0.9 | 1.7725 / 49.6 | element 2 |
| 4 | 18.735 | 1.93 | air |  |
| 5 | 43.989 | 0.7 | 1.5927 / 35.3 | element 3 |
| 6 | 9.278 | 4.13 | 1.7876 / 23.4 | element 4 |
| 7 | 39.195 | d7 | air |  |
| 8 | infinity | 0.5 | air |  |
| 9 | 20.023 | 0.5 | 1.90366 / 31.3 | element 5 |
| 10 | 6.478 | 3.44 | 1.6668 / 33 | element 6 |
| 11 | -45.131 | 1.81 | air |  |
| 12 | infinity | 4.07 | air | stop |
| 13 | 23.643 | 0.5 | 1.90315 / 29.8 | element 7 |
| 14 | 7.074 | 4.61 | 1.7725 / 49.6 | element 8 |
| 15 | -14.898 | d15 | air | asphere |
| 16 | -313.488 | 0.4 | 1.7725 / 49.6 | element 9 |
| 17 | 17.486 | d17 | air |  |
| 18 | -118.257 | 1.8 | 1.5927 / 35.3 | element 10 |
| 19 | -53.165 | 0.2 | air |  |
| 20 | 24.339 | 6.62 | 1.72342 / 38 | element 11 |
| 21 | -15.487 | 0.7 | 1.7876 / 23.4 | element 12 |
| 22 | 1042.853 | d22 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 0 | 8.52216E-06 | -1.06178E-06 | 1.05133E-09 | -1.85188E-10 |
| 22 | 0 | 2.46601E-06 | -3.76847E-08 | 1.71654E-11 | 1.36759E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.09 | mm | 0.0444 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 9.51 | mm | 0.038 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 16.77 | mm | 0.0671 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Image height 7.5 mm at position 1: a field angle of 90 degrees or more can not be set up as an
  angle.
- Image height 13.5 mm at position 2: a field angle of 90 degrees or more can not be set up as an
  angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
