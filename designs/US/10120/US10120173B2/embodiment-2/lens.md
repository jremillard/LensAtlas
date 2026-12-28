# Zoom lens, 18 elements, 11.39 to 222.04 mm, f/4.12 to 4.84

- lens: US10120173B2/embodiment-2
- source: US10120173B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.39 to 222.04
- f_number: 4.12 to 4.84
- half_field_deg: 35.6 to 1.86
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 18 elements and 4 aspheric surfaces. The focal length is 11.39 to 222.04
mm at f/4.12 to 4.84, with a half field of 35.6 to 1.86 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d13 | d15 | d25 | d28 | d33 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 11.39 | 4.12 | 35.6 | 1.25 | 6.09 | 45.09 | 2.06 | 18.16 | 12.03 |
| 2 | 61.47 | 4.63 | 6.65 | 35.33 | 5.37 | 11.72 | 9.89 | 10.61 | 11.75 |
| 3 | 222.04 | 4.84 | 1.86 | 49.94 | 1.23 | 1.26 | 4.41 | 16.79 | 11.06 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 178.057 | 1.96 | 1.834 / 37.2 | element 1 |
| 2 | 60.001 | 7.86 | 1.43875 / 94.9 | element 2 |
| 3 | -272.136 | 0.17 | air |  |
| 4 | 57.855 | 5.83 | 1.497 / 81.5 | element 3 |
| 5 | -3611.688 | 0.17 | air |  |
| 6 | 57.398 | 3.43 | 1.53775 / 74.7 | element 4 |
| 7 | 141.092 | d7 | air |  |
| 8 | -2080.933 | 0.81 | 1.883 / 40.8 | element 5 |
| 9 | 13.493 | 5.5 | air |  |
| 10 | -23.944 | 0.67 | 1.788 / 47.4 | element 6, asphere |
| 11 | 57.657 | 0.17 | air | asphere |
| 12 | 43.172 | 2.83 | 1.92286 / 18.9 | element 7 |
| 13 | -45.354 | d13 | air |  |
| 14 | -28.939 | 0.6 | 1.788 / 47.4 | element 8 |
| 15 | -56.254 | d15 | air |  |
| 16 | infinity | 1.24 | air | stop |
| 17 | 13.007 | 3 | 1.58313 / 59.4 | element 9, asphere |
| 18 | -257.031 | 2.89 | air | asphere |
| 19 | 35.108 | 0.6 | 1.91082 / 35.3 | element 10 |
| 20 | 12.563 | 0.46 | air |  |
| 21 | 16.699 | 2.44 | 1.497 / 81.5 | element 11 |
| 22 | -62.916 | 0.17 | air |  |
| 23 | 19.387 | 0.6 | 1.883 / 40.8 | element 12 |
| 24 | 13.631 | 2.78 | 1.43875 / 94.9 | element 13 |
| 25 | -45.218 | d25 | air |  |
| 26 | 158.534 | 1.33 | 2.00069 / 25.5 | element 14 |
| 27 | -20.449 | 0.6 | 1.883 / 40.8 | element 15 |
| 28 | 13.888 | d28 | air |  |
| 29 | -49.729 | 2.35 | 1.53775 / 74.7 | element 16 |
| 30 | -12.812 | 0.6 | 1.95375 / 32.3 | element 17 |
| 31 | -42.155 | 0.58 | air |  |
| 32 | 43.037 | 2.61 | 1.6398 / 34.5 | element 18 |
| 33 | -29.595 | d33 | air |  |
| 34 | infinity | 2 | 1.51633 / 64.1 |  |
| 35 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | -1.12535 | -2.56278E-05 | 5.485E-08 | -4.2751E-10 |
| 11 | -6.36388 | -2.46799E-05 | 1.11088E-07 | -2.45457E-10 |
| 17 | -0.248049 | -1.31894E-05 | 2.64986E-09 | 8.6289E-10 |
| 18 | -854.422 | 2.95116E-05 | 1.13204E-08 | 4.58515E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.39 | mm | 0.0456 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 14.35 | mm | 0.0574 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.6 deg, position 1 | 7.41 | mm | 0.148 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 61.47 | mm | 0.246 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 14.07 | mm | 0.0563 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 222.04 | mm | 0.888 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 13.37 | mm | 0.111 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
