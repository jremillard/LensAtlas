# Zoom lens, 15 elements, 4.82 to 144.6 mm, f/2.06 to 4.64

- lens: US11703669B2/example-11
- source: US11703669B2
- example: Numerical Example 11, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.82 to 144.6
- f_number: 2.06 to 4.64
- half_field_deg: 34.4 to 1.31
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
15 elements and 4 aspheric surfaces. The focal length is 4.82 to 144.6 mm at f/2.06 to 4.64, with a
half field of 34.4 to 1.31 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d11 | d17 | d24 | d27 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.82 | 2.06 | 34.4 | 0.63 | 44.2 | 12.19 | 3.2 | 1.01121 |
| 2 | 43.04 | 4.06 | 4.38 | 30.49 | 7.38 | 7.45 | 14.89 | 1.022513 |
| 3 | 144.6 | 4.64 | 1.31 | 37.95 | 1.47 | 18.53 | 2.27 | 1.002355 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 156.12 | 1.8 | 1.90525 / 35 | element 1 |
| 2 | 51.549 | 6.07 | 1.497 / 81.5 | element 2 |
| 3 | -253.579 | 0.17 | air |  |
| 4 | 51.153 | 1.38 | 1.95906 / 17.5 | element 3 |
| 5 | 58.369 | 0.17 | air |  |
| 6 | 55.995 | 3.03 | 1.497 / 81.5 | element 4 |
| 7 | 517.843 | 0.17 | air |  |
| 8 | 33.961 | 1.21 | 1.8105 / 22.7 | element 5 |
| 9 | 28.723 | 0.17 | air |  |
| 10 | 28.811 | 3.75 | 1.48424 / 84.3 | element 6 |
| 11 | 100.591 | d11 | air |  |
| 12 | 67.95 | 0.68 | 1.95375 / 32.3 | element 7, asphere |
| 13 | 8.267 | 4.83 | air |  |
| 14 | -14.285 | 0.67 | 1.69699 / 55.5 | element 8 |
| 15 | 28.314 | 0.43 | air |  |
| 16 | 22.745 | 2.04 | 1.95906 / 17.5 | element 9 |
| 17 | -98.785 | d17 | air |  |
| 18 | infinity | 1.48 | air | stop |
| 19 | 10.01 | 4.45 | 1.53775 / 74.7 | element 10, asphere |
| 20 | -55.844 | 1.64 | air | asphere |
| 21 | 29.083 | 0.92 | 1.93291 / 33.7 | element 11 |
| 22 | 9.323 | 0.93 | air |  |
| 23 | 15.147 | 3.48 | 1.5578 / 45.1 | element 12 |
| 24 | 269.455 | d24 | air |  |
| 25 | 20.244 | 4.5 | 1.55332 / 71.7 | element 13, asphere |
| 26 | -9.304 | 3.3 | 1.66664 / 35.4 | element 14 |
| 27 | -23.786 | d27 | air |  |
| 28 | 3288.165 | 1.06 | 1.903 / 19.4 | element 15 |
| 29 | 172.612 | 2.78 | air |  |
| 30 | infinity | 1 | 1.51633 / 64.1 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A16 |
|---|---|---|---|---|---|
| 12 | 53.864 | -3.52212E-06 | -3.26475E-07 | -2.02694E-09 | -3.94506E-17 |
| 19 | -0.0135366 | -6.91436E-05 | -4.01294E-07 | -3.17213E-09 | -4.0912E-16 |
| 20 | 21.5775 | 5.97262E-05 | 1.67368E-08 | 8.51531E-10 | -4.45716E-16 |
| 25 | 5.72628 | -8.90959E-05 | 2.00541E-07 | -3.90543E-08 | 2.41326E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.82 | mm | 0.0193 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.44 | mm | 0.0178 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.4 deg, position 1 | 3.3 | mm | 0.066 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 43.04 | mm | 0.172 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.44 | mm | 0.0215 | printed | TABLE-US-00013 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 4.38 deg, position 2 | 3.3 | mm | 0.066 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 144.6 | mm | 0.578 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.44 | mm | 0.0723 | printed | TABLE-US-00013 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.31 deg, position 3 | 3.3 | mm | 0.066 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 3.13546): the printed height is that without distortion.
- **Doubtful value** `bf_2` (calculated 4.462): printed BF 4.44 is the fixed spacing sum; paraxial
  image at this position is 4.462.
