# Zoom lens, 8 elements, 10.39 to 30 mm, f/2.06 to 5

- lens: US9804371B2/embodiment-3
- source: US9804371B2
- example: Embodiment 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.39 to 30
- f_number: 2.06 to 5
- half_field_deg: 32.37 to 14.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 8 elements and 6 aspheric surfaces. The focal length is 10.39 to 30 mm
at f/2.06 to 5, with a half field of 32.37 to 14.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d6 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 10.39 | 2.06 | 32.37 | 16.85 | 0 | 7.14 | 5.21 |
| 2 | 15.11 | 3.75 | 27.61 | 7.99 | 1.83 | 13.31 | 4.29 |
| 3 | 30 | 5 | 14.75 | 1.48 | -0.03 | 29.43 | 3.12 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -82.319 | 1 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 12.313 | 2.85 | air | asphere |
| 3 | 18.373 | 1.67 | 1.92286 / 18.9 | element 2 |
| 4 | 38.592 | d4 | air |  |
| 5 | infinity | 0 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | 12.294 | 2.44 | 1.88202 / 37.2 | element 3, asphere |
| 8 | -100.47 | 0.2 | air | asphere |
| 9 | 11.723 | 2.39 | 1.883 / 40.8 | element 4 |
| 10 | -39.618 | 0.5 | 1.85478 / 24.8 | element 5 |
| 11 | 6.181 | 2.16 | air |  |
| 12 | -14.313 | 0.5 | 1.80518 / 25.5 | element 6 |
| 13 | -46.991 | 1.58 | 1.85135 / 40.1 | element 7 |
| 14 | -12.467 | 0.3 | air | asphere |
| 15 | infinity | d15 | air |  |
| 16 | 55.332 | 3.27 | 1.59201 / 67 | element 8 |
| 17 | -26.618 | d17 | air | asphere |
| 18 | infinity | 1.09 | 1.51633 / 64.1 |  |
| 19 | infinity | 1.65 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -6.53999E-05 | 1.03279E-06 | -5.71107E-09 | -3.78941E-11 | 4.0026E-13 |
| 2 | 0.266839 | -1.18503E-04 | -1.74807E-07 | 2.7302E-08 | -6.24797E-10 | 3.65406E-12 |
| 7 | 0 | -1.12983E-04 | -7.23586E-07 | 7.23036E-09 | -2.33678E-10 | 0 |
| 8 | 0 | -2.3936E-05 | 4.74398E-07 | -7.99165E-09 | 0 | 0 |
| 14 | 0 | -5.22401E-05 | 5.66201E-07 | -1.72658E-07 | 0 | 0 |
| 17 | 0 | 3.87089E-05 | -3.15568E-07 | 1.3229E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.39 | mm | 0.0416 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.58 | mm | 0.0303 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 15.11 | mm | 0.0604 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.66 | mm | 0.0266 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 30 | mm | 0.12 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.49 | mm | 0.022 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_3` (calculated 5.46333): the printed BF is the distance to the image plane
  (d17 + 1.09/1.51633 + last space = 5.49), the paraxial focus of the table differs slightly
  (5.463).
