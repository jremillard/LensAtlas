# Zoom lens, 9 elements, 15.36 to 43.1 mm, f/3.6 to 6.44

- lens: US12504608B2/example-1
- source: US12504608B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.36 to 43.1
- f_number: 3.6 to 6.44
- half_field_deg: 35.76 to 17.59
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, image pickup apparatus having the
same, and imaging system". It has 9 elements and 3 aspheric surfaces. The focal length is 15.36 to
43.1 mm at f/3.6 to 6.44, with a half field of 35.76 to 17.59 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 15.36 | 3.6 | 35.76 | 27.55 | 1 | 8.81 | 1.2 |
| 2 | 29.82 | 5.1 | 23.75 | 8.81 | 2.08 | 7.73 | 12.44 |
| 3 | 43.1 | 6.44 | 17.59 | 2.88 | 2.5 | 7.31 | 23.02 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -221.703 | 1.5 | 1.72916 / 54.7 | element 1 |
| 2 | 16.954 | 6.4 | air |  |
| 3 | 19 | 2.25 | 1.86966 / 20 | element 2 |
| 4 | 23.218 | d4 | air |  |
| 5 | 81.919 | 1.76 | 1.48749 / 70.2 | element 3 |
| 6 | -38.105 | 0.8 | air |  |
| 7 | 14.108 | 2.23 | 1.7725 / 49.6 | element 4 |
| 8 | -2156.21 | 0.8 | 1.84666 / 23.9 | element 5 |
| 9 | 26.439 | 2.79 | air |  |
| 10 | infinity | 1.58 | air | stop |
| 11 | 18.076 | 1.51 | 1.52996 / 55.8 | element 6, asphere |
| 12 | 46.213 | d12 | air |  |
| 13 | 118.68 | 0.69 | 1.6398 / 34.5 | element 7 |
| 14 | 23.627 | d14 | air |  |
| 15 | -59.048 | 1.8 | 1.52996 / 55.8 | element 8, asphere |
| 16 | 531.466 | d16 | air | asphere |
| 17 | -49.248 | 3.24 | 1.63854 / 55.4 | element 9 |
| 18 | -24.671 | 9.14 | air |  |
| 19 | infinity | 1.24 | 1.51633 / 64.1 |  |
| 20 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 11 | 0 | -1.60955E-05 | 9.84373E-09 | -4.92746E-09 | 0 | 0 |
| 15 | 0 | -8.27348E-04 | 3.81277E-06 | -1.90156E-07 | 0 | 0 |
| 16 | 0 | -6.32281E-04 | 5.39691E-06 | -1.06321E-07 | 5.46165E-10 | 2.8729E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.36 | mm | 0.0614 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 10.45 | mm | 0.0418 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 29.82 | mm | 0.119 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 10.45 | mm | 0.0418 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 43.1 | mm | 0.172 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 10.45 | mm | 0.0418 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
