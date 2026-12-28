# Zoom lens, 20 elements, 28.21 to 131.85 mm, f/4.12 to 5.77

- lens: US8441738B2/example-4
- source: US8441738B2
- example: Numerical Example 4, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.21 to 131.85
- f_number: 4.12 to 5.77
- half_field_deg: 37.48 to 9.32
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 20 elements and 2 aspheric surfaces. The focal length is 28.21 to 131.85 mm at
f/4.12 to 5.77, with a half field of 37.48 to 9.32 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 19 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d18 | d19 | d25 | d30 | d35 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.21 | 4.12 | 37.48 | 1.38 | 19.89 | 13.42 | 1.18 | 10.1 | 55.79 |
| 2 | 56.11 | 4.89 | 21.09 | 20.4 | 12.3 | 6.05 | 5.7 | 5.58 | 70.4 |
| 3 | 131.85 | 5.77 | 9.32 | 42.67 | 4.61 | 2.69 | 10.25 | 1.01 | 82.95 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 316.753 | 2.24 | 1.80518 / 25.4 | element 1 |
| 2 | 130.44 | 13.29 | 1.56907 / 71.3 | element 2 |
| 3 | -9313.789 | 0.19 | air |  |
| 4 | 98.992 | 8.96 | 1.43875 / 94.9 | element 3 |
| 5 | 633.886 | 0.19 | air |  |
| 6 | 58.633 | 9.54 | 1.43875 / 94.9 | element 4 |
| 7 | 163.605 | d7 | air |  |
| 8 | 157.406 | 1.92 | 1.59282 / 68.6 | element 5, asphere |
| 9 | 18.953 | 7.74 | air |  |
| 10 | 258.048 | 1.12 | 1.59282 / 68.6 | element 6 |
| 11 | 32.714 | 0.32 | 1.61937 / 19.2 | element 7 |
| 12 | 25.247 | 3.55 | air |  |
| 13 | 316.365 | 1.28 | 1.72916 / 54.7 | element 8 |
| 14 | 34.154 | 0.24 | air |  |
| 15 | 25.467 | 7.75 | 1.80809 / 22.8 | element 9 |
| 16 | 219.163 | 0.63 | air |  |
| 17 | -244.972 | 1.6 | 1.72916 / 54.7 | element 10 |
| 18 | 143.56 | d18 | air |  |
| 19 | infinity | d19 | air | stop |
| 20 | 38.552 | 1.28 | 1.9027 / 31 | element 11 |
| 21 | 30.234 | 4.16 | 1.45 / 70.2 | element 12 |
| 22 | -194.073 | 0.24 | air |  |
| 23 | 72.417 | 6.88 | 1.56963 / 70 | element 13 |
| 24 | -18.959 | 1.44 | 1.86687 / 40 | element 14 |
| 25 | -33.16 | d25 | air |  |
| 26 | -88.262 | 4.22 | 1.84666 / 23.8 | element 15 |
| 27 | -32.635 | 1.28 | 1.762 / 40.1 | element 16 |
| 28 | 175.443 | 13.92 | air |  |
| 29 | -45.452 | 1.92 | 1.60311 / 60.6 | element 17 |
| 30 | -161.238 | d30 | air |  |
| 31 | 203.416 | 9.24 | 1.43875 / 94.9 | element 18 |
| 32 | -37.372 | 0.19 | air | asphere |
| 33 | 63.849 | 13.54 | 1.43875 / 94.9 | element 19 |
| 34 | -40.25 | 3.36 | 1.7495 / 35.3 | element 20 |
| 35 | -113.706 | d35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | -28.5174 | -1.81277E-06 | 2.28762E-09 | -3.85154E-12 | 2.83005E-15 | 9.55612E-19 |
| 32 | -1.70012 | -1.61311E-06 | 3.66797E-10 | 7.38365E-12 | -1.54765E-14 | 8.38691E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.21 | mm | 0.113 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 55.79 | mm | 0.223 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.48 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 56.11 | mm | 0.224 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 70.4 | mm | 0.282 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.09 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 131.85 | mm | 0.527 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 82.95 | mm | 0.332 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 9.32 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 20.5687): the printed height is that without distortion.
