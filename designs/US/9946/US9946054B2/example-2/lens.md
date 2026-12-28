# Zoom lens, 15 elements, 3.9 to 255 mm, f/3.5 to 6.69

- lens: US9946054B2/example-2
- source: US9946054B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.9 to 255
- f_number: 3.5 to 6.69
- half_field_deg: 39.17 to 0.87
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 15 elements and 2 aspheric surfaces. The focal length is 3.9 to 255 mm
at f/3.5 to 6.69, with a half field of 39.17 to 0.87 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d21 | d24 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.9 | 3.5 | 39.17 | 0.75 | 32.86 | 13.38 | 2 | 2.88 | 9 |
| 2 | 31.53 | 5.7 | 7.01 | 44.84 | 3.7 | 10.44 | 8.32 | 16.77 | 10.05 |
| 3 | 255 | 6.69 | 0.87 | 70.29 | 0.66 | 0.56 | 12.76 | 22.31 | 5.41 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.232 | 1.4 | 1.91082 / 35.3 | element 1 |
| 2 | 52.771 | 5.37 | 1.497 / 81.5 | element 2 |
| 3 | -420.406 | 0.05 | air |  |
| 4 | 48.381 | 4.03 | 1.497 / 81.5 | element 3 |
| 5 | 216.694 | d5 | air |  |
| 6 | 229.85 | 0.7 | 1.83481 / 42.7 | element 4 |
| 7 | 8.332 | 3.9 | air |  |
| 8 | -70.021 | 0.55 | 1.804 / 46.6 | element 5 |
| 9 | 70.021 | 1.35 | air |  |
| 10 | -24.945 | 0.55 | 1.83481 / 42.7 | element 6 |
| 11 | 121.408 | 0.05 | air |  |
| 12 | 25.636 | 1.71 | 1.95906 / 17.5 | element 7 |
| 13 | -151.151 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 9.885 | 2.8 | 1.55332 / 71.7 | element 8, asphere |
| 16 | -53.041 | 1.88 | air | asphere |
| 17 | 26.863 | 0.5 | 1.7725 / 49.6 | element 9 |
| 18 | 9.379 | 0.48 | air |  |
| 19 | 11.452 | 0.5 | 1.80518 / 25.4 | element 10 |
| 20 | 8.167 | 3.7 | 1.497 / 81.5 | element 11 |
| 21 | -18.467 | d21 | air |  |
| 22 | -82.609 | 0.35 | 1.7725 / 49.6 | element 12 |
| 23 | 7.654 | 1.3 | 1.68893 / 31.1 | element 13 |
| 24 | 16.606 | d24 | air |  |
| 25 | 21.561 | 2.76 | 1.65844 / 50.9 | element 14 |
| 26 | -16.819 | 0.46 | 1.95906 / 17.5 | element 15 |
| 27 | -26.253 | d27 | air |  |
| 28 | infinity | 1 | 1.51633 / 64.1 |  |
| 29 | infinity | 1.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | 0 | -8.8667E-05 | 5.68922E-07 | -5.36819E-08 |
| 16 | 0 | 8.46965E-05 | 6.80374E-07 | -5.79594E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.9 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 11.06 | mm | 0.0442 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.17 deg, position 1 | 3.18 | mm | 0.0636 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 31.53 | mm | 0.126 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 12.11 | mm | 0.0484 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 7.01 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 255 | mm | 1.02 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 7.47 | mm | 0.128 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 0.87 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, aspheric
  terms.
- **Doubtful value** `ih_1` (calculated 2.70959): the printed height is that without distortion.
