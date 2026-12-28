# Zoom lens, 8 elements, 10.38 to 30 mm, f/2.06 to 4.9

- lens: US9804371B2/embodiment-2
- source: US9804371B2
- example: Embodiment 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.38 to 30
- f_number: 2.06 to 4.9
- half_field_deg: 32.4 to 14.76
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 8 elements and 6 aspheric surfaces. The focal length is 10.38 to 30 mm
at f/2.06 to 4.9, with a half field of 32.4 to 14.76 degrees. The table gives 3 positions.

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
| 1 | 10.38 | 2.06 | 32.4 | 16.72 | 0 | 7.42 | 5.2 |
| 2 | 15.05 | 3.75 | 27.69 | 8.04 | 1.79 | 13.79 | 4.09 |
| 3 | 30 | 4.9 | 14.76 | 1.41 | -0.06 | 30.02 | 2.84 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -78.561 | 1 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 12.165 | 2.8 | air | asphere |
| 3 | 18.776 | 1.7 | 1.92286 / 18.9 | element 2 |
| 4 | 42.161 | d4 | air |  |
| 5 | infinity | 0 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | 11.768 | 2.44 | 1.88202 / 37.2 | element 3, asphere |
| 8 | -121.336 | 0.2 | air | asphere |
| 9 | 11.842 | 2.25 | 1.883 / 40.8 | element 4 |
| 10 | -54.983 | 0.5 | 1.85478 / 24.8 | element 5 |
| 11 | 5.89 | 2.26 | air |  |
| 12 | -16.098 | 0.5 | 1.80518 / 25.5 | element 6 |
| 13 | -77.129 | 1.52 | 1.85135 / 40.1 | element 7 |
| 14 | -12.375 | 0.35 | air | asphere |
| 15 | infinity | d15 | air |  |
| 16 | 48.509 | 3.25 | 1.59201 / 67 | element 8 |
| 17 | -29.208 | d17 | air | asphere |
| 18 | infinity | 1.09 | 1.51633 / 64.1 |  |
| 19 | infinity | 1.66 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -6.00714E-05 | 9.48455E-07 | -5.40961E-09 | -3.59022E-11 | 3.96262E-13 |
| 2 | 0.211723 | -1.16286E-04 | -2.86255E-07 | 2.77229E-08 | -6.32914E-10 | 3.83216E-12 |
| 7 | 0 | -1.27092E-04 | -1.64931E-06 | 5.16661E-09 | 4.11488E-10 | 0 |
| 8 | 0 | -1.70868E-05 | -1.18433E-06 | 4.19252E-08 | 0 | 0 |
| 14 | 0 | -1.06952E-04 | 1.29357E-07 | -2.96354E-07 | 0 | 0 |
| 17 | 0 | 3.41929E-05 | -2.95225E-07 | 1.2783E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.38 | mm | 0.0415 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.58 | mm | 0.0303 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 15.05 | mm | 0.0602 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.46 | mm | 0.0258 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 30 | mm | 0.12 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.21 | mm | 0.0208 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_2` (calculated 6.49552): the printed BF is the distance to the image plane
  (d17 + 1.09/1.51633 + last space = 6.47), the paraxial focus of the table differs slightly
  (6.496).
- **Doubtful value** `bf_3` (calculated 5.26797): the printed BF is the distance to the image plane
  (d17 + 1.09/1.51633 + last space = 5.22), the paraxial focus of the table differs slightly
  (5.268).
