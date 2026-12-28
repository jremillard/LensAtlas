# Zoom lens, 15 elements, 10.31 to 201.07 mm, f/3.61

- lens: US10197780B2/data-5
- source: US10197780B2
- example: Numerical Data 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.31 to 201.07
- f_number: 3.61
- half_field_deg: 35.58 to 2.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 15 elements and 6 aspheric surfaces. The focal length is 10.31 to 201.07
mm at f/3.61, with a half field of 35.58 to 2.12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d13 | d15 | d16 | d19 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 10.31 | 3.61 | 35.58 | 0.87 | 10.99 | 58.36 | 13.75 | 17.24 | 4.43 |
| 2 | 61.89 | 3.61 | 6.78 | 41.58 | 5.95 | 2.81 | 14.6 | 15.72 | 24.97 |
| 3 | 201.07 | 3.61 | 2.12 | 51.76 | 1.49 | 1.11 | 2.32 | 3 | 45.94 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 202.557 | 2.98 | 1.883 / 40.8 | element 1 |
| 2 | 78.264 | 23.32 | 1.497 / 81.5 | element 2 |
| 3 | -561.279 | 1.19 | air |  |
| 4 | 85.73 | 7.92 | 1.497 / 81.5 | element 3 |
| 5 | 450.175 | 1.11 | air |  |
| 6 | 62.379 | 7.15 | 1.497 / 81.5 | element 4 |
| 7 | 337.615 | d7 | air |  |
| 8 | 263.8 | 1.1 | 1.7725 / 49.6 | element 5 |
| 9 | 20.238 | 9.32 | air |  |
| 10 | -342.665 | 1.17 | 1.43875 / 94.9 | element 6 |
| 11 | 53.483 | 5.69 | air |  |
| 12 | -38.19 | 1.52 | 1.43875 / 94.9 | element 7, asphere |
| 13 | 250.051 | d13 | air | asphere |
| 14 | 121.858 | 2.63 | 1.95906 / 17.5 | element 8, asphere |
| 15 | -264.222 | d15 | air | asphere |
| 16 | infinity | d16 | air | stop |
| 17 | -36.315 | 1.49 | 1.83481 / 42.7 | element 9 |
| 18 | -80.921 | 1.49 | 1.71999 / 50.2 | element 10 |
| 19 | -73.468 | d19 | air |  |
| 20 | 22.716 | 5.59 | 1.713 / 53.9 | element 11, asphere |
| 21 | 111.08 | 5.59 | air |  |
| 22 | 213.598 | 1.19 | 1.801 / 35 | element 12 |
| 23 | 19.844 | 0.63 | air |  |
| 24 | 18.543 | 5.05 | 1.43875 / 94.9 | element 13, asphere |
| 25 | -40.302 | d25 | air |  |
| 26 | 50.377 | 2.31 | 1.734 / 51.5 | element 14 |
| 27 | 237.179 | 1.42 | 1.497 / 81.5 | element 15 |
| 28 | 144.761 | 30 | air |  |
| 29 | infinity | 1.8 | 1.51633 / 64.1 |  |
| 30 | infinity | 9.11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | -13.3698 | 7.42946E-06 | -8.57142E-08 | -4.61911E-11 |
| 13 | 241.634 | 2.49801E-05 | -1.2893E-07 | -2.7181E-11 |
| 14 | 36.994 | -1.22378E-05 | -1.37613E-08 | -2.29172E-10 |
| 15 | -781.325 | -1.3386E-05 | -1.25441E-08 | -1.57233E-10 |
| 20 | 0.469045 | -7.13347E-06 | -1.55786E-08 | -6.16238E-11 |
| 24 | 0.165915 | -3.14013E-05 | -1.25096E-08 | -1.10245E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.31 | mm | 0.0412 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 40.3 | mm | 0.161 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 61.89 | mm | 0.248 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 40.3 | mm | 0.161 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 201.07 | mm | 0.804 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 40.3 | mm | 0.161 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
