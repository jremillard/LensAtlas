# Zoom lens, 17 elements, 56.6 to 195 mm, f/4.5 to 6.45

- lens: US9274325B2/example-1
- source: US9274325B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 56.6 to 195
- f_number: 4.5 to 6.45
- half_field_deg: 13.57 to 4.01
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup device provided
with the same". It has 17 elements and 2 aspheric surfaces. The focal length is 56.6 to 195 mm at
f/4.5 to 6.45, with a half field of 13.57 to 4.01 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d23 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 56.6 | 4.5 | 13.57 | 1.4 | 15.35 | 2 | 15 |
| 2 | 134 | 5.7 | 5.82 | 26.09 | 4.17 | 4.54 | 25.68 |
| 3 | 195 | 6.45 | 4.01 | 34.14 | 0.8 | 2.1 | 38.08 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.579 | 3 | 1.48749 / 70.2 | element 1 |
| 2 | 187.623 | 0.2 | air |  |
| 3 | 72.401 | 1.5 | 1.8061 / 40.9 | element 2 |
| 4 | 32.025 | 5.2 | 1.48749 / 70.2 | element 3 |
| 5 | -270.27 | d5 | air |  |
| 6 | -108.486 | 0.9 | 1.72 / 50.2 | element 4 |
| 7 | 16.905 | 2.7 | 1.84666 / 23.9 | element 5 |
| 8 | 41.931 | 2.01 | air |  |
| 9 | -34.559 | 0.9 | 1.7725 / 49.6 | element 6 |
| 10 | 270.27 | d10 | air |  |
| 11 | 21.716 | 3.6 | 1.66672 / 48.3 | element 7 |
| 12 | -147.608 | 1.9 | air |  |
| 13 | 16.044 | 5 | 1.497 / 81.5 | element 8 |
| 14 | -65.374 | 0.9 | 1.84666 / 23.9 | element 9 |
| 15 | 32.233 | 2.9 | air |  |
| 16 | infinity | 3.1 | air | stop |
| 17 | 98.001 | 2.2 | 1.58313 / 59.4 | element 10, asphere |
| 18 | 5000 | 3.5 | air | asphere |
| 19 | -74.987 | 1.5 | 1.8061 / 33.3 | element 11 |
| 20 | -18.582 | 0.6 | 1.6935 / 53.2 | element 12 |
| 21 | 24.83 | 3 | air |  |
| 22 | 18.004 | 2.8 | 1.48749 / 70.2 | element 13 |
| 23 | -32.642 | d23 | air |  |
| 24 | 258.313 | 0.6 | 1.6968 / 55.5 | element 14 |
| 25 | 11.294 | 2 | 1.54072 / 47.2 | element 15 |
| 26 | 29.836 | 12.63 | air |  |
| 27 | -28.543 | 3.3 | 1.762 / 40.1 | element 16 |
| 28 | -13.619 | 1 | 1.51633 / 64.1 | element 17 |
| 29 | -72.548 | d29 | air |  |
| 30 | infinity | 1.7 | 1.544 / 60 |  |
| 31 | infinity | 1.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 17 | 0 | -7.4698E-05 | 6.83135E-07 | 6.66992E-09 | -5.06108E-11 | -9.57784E-14 |
| 18 | 0 | 4.14298E-05 | 1.13094E-06 | 6.67895E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.6 | mm | 0.226 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 17.7 | mm | 0.0708 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 13.57 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 134 | mm | 0.536 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 28.38 | mm | 0.114 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.82 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 40.78 | mm | 0.163 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.01 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, conic constants.
- **Doubtful values** `ih_2` (calculated 13.9382), `ih_3` (calculated 13.9523): the printed height
  is that without distortion.
