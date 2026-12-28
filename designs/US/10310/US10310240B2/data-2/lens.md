# Zoom lens, 12 elements, 4.2 to 41.91 mm, f/1.5 to 4

- lens: US10310240B2/data-2
- source: US10310240B2
- example: Numerical Data 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.2 to 41.91
- f_number: 1.5 to 4
- half_field_deg: 52.7 to 5.96
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements and 5 aspheric surfaces. The focal length is 4.2 to 41.91 mm
at f/1.5 to 4, with a half field of 52.7 to 5.96 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d9 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 4.2 | 1.5 | 52.7 | 0.6 | 54.38 | 1.83 | 2.47 |
| 2 | 19.7 | 2.43 | 12.3 | 30.43 | 11.09 | 5.46 | 12.28 |
| 3 | 41.91 | 4 | 5.96 | 19.54 | 1.8 | 8.93 | 28.99 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.86 | 4.36 | 1.60311 / 60.6 | element 1 |
| 2 | 71.433 | d2 | air |  |
| 3 | 44.163 | 1.3 | 1.8515 / 40.8 | element 2 |
| 4 | 14.618 | 8.17 | air |  |
| 5 | 1031.57 | 0.95 | 1.804 / 46.6 | element 3 |
| 6 | 39.093 | 3.49 | air |  |
| 7 | -50.024 | 0.8 | 1.59522 / 67.7 | element 4 |
| 8 | 26.927 | 2.54 | 1.95906 / 17.5 | element 5 |
| 9 | 75.158 | d9 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 11.978 | 5.21 | 1.55332 / 71.7 | element 6, asphere |
| 12 | -80.936 | 2.68 | air | asphere |
| 13 | 28.283 | 0.5 | 1.8061 / 33.3 | element 7 |
| 14 | 11.645 | 1.11 | air |  |
| 15 | 16.198 | 0.5 | 2.00069 / 25.5 | element 8 |
| 16 | 12.302 | 6.37 | 1.55332 / 71.7 | element 9 |
| 17 | -30.391 | 0.54 | air | asphere |
| 18 | 10.596 | 2.52 | 1.59522 / 67.7 | element 10 |
| 19 | 20.604 | d19 | air |  |
| 20 | -14567.299 | 0.5 | 1.58313 / 59.4 | element 11, asphere |
| 21 | 7.293 | d21 | air | asphere |
| 22 | 31.334 | 2.25 | 1.60311 / 60.6 | element 12 |
| 23 | -17.897 | 3.54 | air |  |
| 24 | infinity | 1.99 | 1.51633 / 64.1 |  |
| 25 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -0.275567 | -2.87828E-05 | -9.54766E-08 | 3.17602E-10 | -1.31061E-11 |
| 12 | 0 | 3.88153E-05 | -4.3397E-08 | -1.10005E-09 | 0 |
| 17 | 1.0143 | -8.36334E-06 | 4.75254E-08 | 1.36509E-09 | -9.95755E-12 |
| 20 | 15335200 | 1.72795E-04 | -1.27453E-05 | -1.76767E-07 | 1.8343E-08 |
| 21 | 0 | 3.56843E-04 | -1.46894E-05 | -1.46892E-07 | 1.50997E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.2 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.35 | mm | 0.0214 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 52.7 deg, position 1 | 4.3 | mm | 0.086 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 19.7 | mm | 0.0788 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.35 | mm | 0.0214 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 12.3 deg, position 2 | 4.3 | mm | 0.086 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 41.91 | mm | 0.168 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.35 | mm | 0.0214 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.96 deg, position 3 | 4.3 | mm | 0.086 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `bf_2` (calculated 5.38557), `bf_3` (calculated 5.4072): the patent prints one
  BF for all zoom positions; the rounded table spaces and radii move the paraxial focus by up to
  0.08 mm.
