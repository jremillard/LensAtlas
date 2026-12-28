# Zoom lens, 14 elements, 4.64 to 179.99 mm, f/1.65 to 4.6

- lens: US9939620B2/data-5
- source: US9939620B2
- example: Numerical Data 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 4.64 to 179.99
- f_number: 1.65 to 4.6
- half_field_deg: 32.89 to 0.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 14 elements and 3 aspheric surfaces. The focal length is 4.64 to 179.99
mm at f/1.65 to 4.6, with a half field of 32.89 to 0.95 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d14 | d21 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 4.64 | 1.65 | 32.89 | 0.6 | 42.92 | 7.64 | 11.44 |
| 2 | 9.33 | 1.92 | 17.83 | 15.89 | 27.63 | 5.33 | 13.75 |
| 3 | 39.14 | 2.74 | 4.38 | 33.59 | 9.93 | 2.76 | 16.32 |
| 4 | 179.99 | 4.6 | 0.95 | 40.83 | 2.69 | 17.08 | 2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 174.209 | 1.5 | 1.95375 / 32.3 | element 1 |
| 2 | 59.606 | 7.19 | 1.497 / 81.5 | element 2 |
| 3 | -232.79 | 0.15 | air |  |
| 4 | 57.418 | 5.11 | 1.497 / 81.5 | element 3 |
| 5 | 2552.334 | 0.1 | air |  |
| 6 | 37.157 | 3.84 | 1.59522 / 67.7 | element 4 |
| 7 | 89.811 | d7 | air |  |
| 8 | 54.494 | 0.55 | 2.001 / 29.1 | element 5 |
| 9 | 8.54 | 3.81 | air |  |
| 10 | -50.421 | 0.5 | 1.91082 / 35.3 | element 6 |
| 11 | 24.217 | 0.79 | air |  |
| 12 | 17.102 | 3.28 | 1.95906 / 17.5 | element 7 |
| 13 | -57.577 | 0.5 | 1.91082 / 35.3 | element 8 |
| 14 | 77.3 | d14 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 16.249 | 3.06 | 1.713 / 53.9 | element 9 |
| 17 | 331.428 | 9.41 | air |  |
| 18 | -13.164 | 1 | 1.88202 / 37.2 | element 10, asphere |
| 19 | 19.324 | 0.87 | air | asphere |
| 20 | 23.243 | 4.55 | 1.497 / 81.5 | element 11 |
| 21 | -11.353 | d21 | air |  |
| 22 | 15.785 | 5.41 | 1.4971 / 81.6 | element 12, asphere |
| 23 | -17.873 | 0.6 | 1.92286 / 18.9 | element 13 |
| 24 | -20.541 | d24 | air |  |
| 25 | 37.927 | 0.5 | 1.7725 / 49.6 | element 14 |
| 26 | 33.332 | 1 | air |  |
| 27 | infinity | 1.44 | 1.51633 / 64.1 |  |
| 28 | infinity | 3.81 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 2.01519 | -1.01119E-05 | 3.42713E-06 | 5.34517E-08 | 1.16196E-13 |
| 19 | -0.576782 | -6.61263E-05 | 2.94737E-06 | -1.43738E-08 | 9.78697E-13 |
| 22 | -0.907988 | -3.22561E-05 | -9.81704E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.64 | mm | 0.0186 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.75 | mm | 0.023 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.89 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 9.33 | mm | 0.0373 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.75 | mm | 0.023 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.83 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 39.14 | mm | 0.157 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.75 | mm | 0.023 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.38 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00005 or the text next to it |
| f_4 | focal length | position 4 | 179.99 | mm | 0.72 | printed | TABLE-US-00005 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 5.75 | mm | 0.09 | printed | TABLE-US-00005 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 0.95 deg, position 4 | 3 | mm | 0.06 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 2.87398), `ih_2` (calculated 3.13321): the printed height
  is that without distortion.
