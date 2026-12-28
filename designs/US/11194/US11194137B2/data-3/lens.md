# Zoom lens, 15 elements, 8.01 to 15.3 mm, f/3.78 to 4.6

- lens: US11194137B2/data-3
- source: US11194137B2
- example: Numerical Data 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 8.01 to 15.3
- f_number: 3.78 to 4.6
- half_field_deg: 88.65 to 91.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including same". It has 15 elements and 3 aspheric surfaces. The focal length is 8.01 to 15.3 mm at
f/3.78 to 4.6, with a half field of 88.65 to 91.55 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d18 | d28 |
|---|---|---|---|---|---|---|
| 1 | 8.01 | 3.78 | 88.65 | 20.47 | 4.8 | 12 |
| 2 | 15.3 | 4.6 | 91.55 | 3.08 | 4.07 | 28.46 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.49 | 2 | 1.7725 / 49.6 | element 1 |
| 2 | 13.088 | 13.22 | air |  |
| 3 | -87.448 | 1.2 | 1.76385 / 48.5 | element 2 |
| 4 | 56.343 | 3.18 | air |  |
| 5 | -60.484 | 1.2 | 1.7725 / 49.6 | element 3 |
| 6 | 29.439 | 0.15 | air |  |
| 7 | 26.298 | 6.32 | 1.7876 / 23.4 | element 4 |
| 8 | -33.786 | 4.5 | air |  |
| 9 | -24.786 | 1 | 1.84666 / 23.8 | element 5, asphere |
| 10 | -50.968 | d10 | air |  |
| 11 | infinity | 1.58 | air |  |
| 12 | 23.084 | 4.8 | 1.58313 / 59.4 | element 6, asphere |
| 13 | -11.573 | 0.7 | 1.801 / 35 | element 7 |
| 14 | -20.802 | 0.15 | air |  |
| 15 | 83.388 | 1.8 | 1.8044 / 39.6 | element 8 |
| 16 | -25.168 | 0.7 | 1.90366 / 31.3 | element 9 |
| 17 | -236.86 | 1.06 | air |  |
| 18 | infinity | d18 | air | stop |
| 19 | 31.814 | 0.7 | 1.83481 / 42.7 | element 10 |
| 20 | 17.928 | 6.19 | air |  |
| 21 | -94.148 | 0.7 | 1.90366 / 31.3 | element 11 |
| 22 | 33.362 | 4 | 1.5927 / 35.3 | element 12 |
| 23 | -53.356 | 0.15 | air |  |
| 24 | 28.697 | 1 | 1.854 / 40.4 | element 13, asphere |
| 25 | 18.15 | 6.92 | 1.497 / 81.5 | element 14 |
| 26 | -375.979 | 0.15 | air |  |
| 27 | 34.785 | 4.58 | 1.56732 / 42.8 | element 15 |
| 28 | 140 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 4.69356E-06 | -1.22814E-07 | 1.34084E-09 | -5.51465E-12 |
| 12 | 0 | -3.21536E-05 | 2.7172E-07 | -3.2472E-09 | 9.35193E-12 |
| 24 | 0 | -3.17129E-06 | 3.78703E-08 | -1.62056E-10 | 5.04675E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.01 | mm | 0.032 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 12 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 88.65 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 15.3 | mm | 0.0612 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 28.46 | mm | 0.114 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Image height 21.64 mm at position 2: a field angle of 90 degrees or more can not be set up as an
  angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (no ray gets through): no ray gets through at this field.
