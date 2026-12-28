# Zoom lens, 13 elements, 5.13 to 49.01 mm, f/3.89 to 6.81

- lens: US8432464B2/example-2
- source: US8432464B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.13 to 49.01
- f_number: 3.89 to 6.81
- half_field_deg: 40.72 to 4.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system for image pickup apparatus".
It has 13 elements and 8 aspheric surfaces. The focal length is 5.13 to 49.01 mm at f/3.89 to 6.81,
with a half field of 40.72 to 4.19 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d13 | d16 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 5.13 | 3.89 | 40.72 | 1 | 15.05 | 6.98 | 4.2 |
| 2 | 15.62 | 5.69 | 13.03 | 9.5 | 6.54 | 3.23 | 8.11 |
| 3 | 49.01 | 6.81 | 4.19 | 15.56 | 0.5 | 2.6 | 8.56 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.127 | 0.5 | 2.00069 / 25.46 | element 1 |
| 2 | 14.313 | 2.6 | air |  |
| 3 | infinity | 12 | 1.90366 / 31.32 |  |
| 4 | infinity | 0.21 | air |  |
| 5 | -225.691 | 1.59 | 1.7432 / 49.34 | element 2, asphere |
| 6 | -21.762 | 0.2 | air | asphere |
| 7 | 14.439 | 2.9 | 1.497 / 81.54 | element 3, asphere |
| 8 | -44.212 | d8 | air |  |
| 9 | -8.11 | 0.3 | 1.902 / 25.1 | element 4, asphere |
| 10 | 9.442 | 0.5 | air | asphere |
| 11 | 13.99 | 2.16 | 1.94595 / 17.98 | element 5 |
| 12 | -7.826 | 0.3 | 1.883 / 40.76 | element 6 |
| 13 | 14.833 | d13 | air |  |
| 14 | 10.087 | 1.6 | 1.61881 / 63.85 | element 7, asphere |
| 15 | -62.72 | 0.2 | air | asphere |
| 16 | infinity | d16 | air | stop |
| 17 | 15.018 | 3.03 | 1.497 / 81.54 | element 8, asphere |
| 18 | -5.518 | 0.3 | 1.85026 / 32.27 | element 9 |
| 19 | -8.771 | d19 | air |  |
| 20 | -90.962 | 0.3 | 2.00069 / 25.46 | element 10 |
| 21 | 4.387 | 2.74 | 1.51633 / 64.14 | element 11 |
| 22 | 55.476 | 5.55 | air |  |
| 23 | 27.971 | 0.3 | 1.788 / 47.37 | element 12 |
| 24 | 13.293 | 2.45 | 2.00178 / 19.32 | element 13 |
| 25 | -21.675 | 0.2 | air |  |
| 26 | infinity | 0.5 | 1.5488 / 67 |  |
| 27 | infinity | 0.5 | air |  |
| 28 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 29 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 5.06395E-06 | 7.51622E-08 | 1.38532E-09 | -6.90374E-12 |
| 6 | 0 | -6.23781E-06 | -3.50013E-08 | 1.35599E-09 | -1.27928E-24 |
| 7 | 0 | -2.62339E-05 | -1.8364E-07 | 1.11207E-13 | 7.84124E-26 |
| 9 | -0.059 | 7.5013E-04 | 1.44278E-05 | -5.98152E-07 | -9.09258E-26 |
| 10 | 0 | -2.11408E-04 | 2.12777E-05 | -3.47033E-07 | -3.6835E-25 |
| 14 | 1.852 | -3.47949E-04 | -7.39738E-06 | 1.51684E-07 | 1.93639E-26 |
| 15 | 2.759 | 6.04137E-05 | -4.24405E-06 | 3.64538E-07 | 2.56493E-26 |
| 17 | -2.277 | -1.63104E-04 | 1.89728E-07 | 3.17801E-07 | -5.84793E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.13 | mm | 0.0205 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.73 | mm | 0.00692 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.72 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 15.62 | mm | 0.0625 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.73 | mm | 0.00781 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 49.01 | mm | 0.196 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.73 | mm | 0.0245 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `bf_2` (calculated 1.69947), `bf_3` (calculated 1.65404): printed BF 1.72/1.73
  is the table's fixed spacing in air; the paraxial focus of the printed rounded table differs by up
  to 0.08.
