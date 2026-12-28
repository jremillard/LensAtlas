# Zoom lens, 12 elements, 18.61 to 53.35 mm, f/3.54 to 5.87

- lens: US9874733B2/embodiment-4
- source: US9874733B2
- example: Embodiment 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.61 to 53.35
- f_number: 3.54 to 5.87
- half_field_deg: 36.28 to 14.36
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements and 5 aspheric surfaces. The focal length is 18.61 to 53.35
mm at f/3.54 to 5.87, with a half field of 36.28 to 14.36 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d8 | d10 | d16 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.61 | 3.54 | 36.28 | 33.54 | 4.71 | 2.59 | 2.6 | 7.41 | 35.08 |
| 2 | 34 | 4.56 | 21.89 | 10.75 | 6.18 | 1.12 | 5.71 | 4.3 | 50.24 |
| 3 | 53.35 | 5.87 | 14.36 | 1 | 6.87 | 0.43 | 8.45 | 1.56 | 69.67 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.63 | 1.2 | 1.60311 / 60.6 | element 1 |
| 2 | 14.211 | 7.85 | air |  |
| 3 | 67.441 | 1.8 | 1.52996 / 55.8 | element 2, asphere |
| 4 | 20.164 | 1.47 | air | asphere |
| 5 | 31.961 | 3.56 | 1.607 / 27 | element 3, asphere |
| 6 | 554.791 | d6 | air | asphere |
| 7 | 39.378 | 2.17 | 1.48749 / 70.2 | element 4 |
| 8 | -68.407 | d8 | air |  |
| 9 | -27.462 | 0.6 | 1.65844 / 50.9 | element 5 |
| 10 | 192.247 | d10 | air |  |
| 11 | 39.474 | 3.05 | 1.54115 / 48.3 | element 6 |
| 12 | -34.003 | 0.52 | air |  |
| 13 | 32.852 | 3.4 | 1.48749 / 70.2 | element 7 |
| 14 | -27.367 | 0.6 | 1.84666 / 23.8 | element 8 |
| 15 | -71.484 | 1 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | -144.634 | 0.6 | 1.6398 / 34.5 | element 9 |
| 18 | 13.08 | 2.42 | 1.73249 / 29.3 | element 10 |
| 19 | 38.276 | d19 | air |  |
| 20 | 237.247 | 1.7 | 1.52996 / 55.8 | element 11 |
| 21 | 165.297 | 0.3 | air | asphere |
| 22 | 230.092 | 1.96 | 1.51633 / 64.1 | element 12 |
| 23 | -41.805 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0.362521 | -1.47093E-05 | 5.69429E-07 | -6.5244E-09 | 2.63608E-11 | -3.21282E-14 |
| 4 | 0.320136 | -9.49699E-05 | 2.15185E-06 | -3.05065E-08 | 1.73315E-10 | -3.77321E-13 |
| 5 | 0 | -6.25809E-05 | 1.83044E-06 | -2.54929E-08 | 1.59705E-10 | -3.50033E-13 |
| 6 | 0 | -3.42857E-05 | 6.55764E-07 | -1.01352E-08 | 7.10426E-11 | -1.53571E-13 |
| 21 | 0 | 3.18801E-05 | 1.14735E-07 | -2.21204E-09 | 3.68005E-11 | -1.9968E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.61 | mm | 0.0744 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 35.08 | mm | 0.14 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.28 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 34 | mm | 0.136 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 50.24 | mm | 0.201 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.89 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 53.35 | mm | 0.213 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 69.67 | mm | 0.279 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.36 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 13.0062): the printed height is that without distortion.
