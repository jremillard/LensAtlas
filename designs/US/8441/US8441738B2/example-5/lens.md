# Zoom lens, 18 elements, 29.77 to 307.06 mm, f/3.31 to 5.85

- lens: US8441738B2/example-5
- source: US8441738B2
- example: Numerical Example 5, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.77 to 307.06
- f_number: 3.31 to 5.85
- half_field_deg: 36 to 4.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 18 elements and 3 aspheric surfaces. The focal length is 29.77 to 307.06 mm at
f/3.31 to 5.85, with a half field of 36 to 4.03 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d15 | d21 | d24 | d26 | d31 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 29.77 | 3.31 | 36 | 2.75 | 34.3 | 7.47 | 4.5 | 12.83 | 61.72 |
| 2 | 93.64 | 4.71 | 13.01 | 46.02 | 17.7 | 14.85 | 4.59 | 5.34 | 89.4 |
| 3 | 307.06 | 5.85 | 4.03 | 81.01 | 5.62 | 18.83 | 5.26 | 0.69 | 106.84 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 131.487 | 3.19 | 1.84666 / 23.8 | element 1 |
| 2 | 91.088 | 13.76 | 1.497 / 81.5 | element 2 |
| 3 | -917.791 | 0.28 | air |  |
| 4 | 83.177 | 7.18 | 1.56907 / 71.3 | element 3 |
| 5 | 191.287 | d5 | air |  |
| 6 | 73.03 | 0.07 | 1.51742 / 52.4 | element 4, asphere |
| 7 | 77.767 | 1.88 | 1.72916 / 54.7 | element 5 |
| 8 | 19.799 | 9.8 | air |  |
| 9 | -63.927 | 1.61 | 1.7725 / 49.6 | element 6 |
| 10 | 91.842 | 0.32 | 1.61937 / 19.2 | element 7 |
| 11 | 49.795 | 0.21 | air |  |
| 12 | 29.437 | 7.18 | 1.84666 / 23.8 | element 8 |
| 13 | -53.513 | 0.63 | air |  |
| 14 | -39.182 | 1.42 | 1.83481 / 42.7 | element 9 |
| 15 | 53.633 | d15 | air |  |
| 16 | infinity | 0.87 | air | stop |
| 17 | 42.969 | 1.29 | 1.80518 / 25.4 | element 10 |
| 18 | 24.17 | 6.76 | 1.497 / 81.5 | element 11 |
| 19 | -70.641 | 0.1 | air |  |
| 20 | 41.273 | 4.93 | 1.48749 / 70.2 | element 12, asphere |
| 21 | -130.825 | d21 | air |  |
| 22 | -104.845 | 2.93 | 1.84666 / 23.8 | element 13 |
| 23 | -26.456 | 0.96 | 1.757 / 47.8 | element 14 |
| 24 | 70.908 | d24 | air |  |
| 25 | -23.037 | 1.45 | 1.7725 / 49.6 | element 15 |
| 26 | -33.297 | d26 | air |  |
| 27 | 64.945 | 8.14 | 1.58313 / 59.4 | element 16 |
| 28 | -30.906 | 0.24 | air | asphere |
| 29 | 139.584 | 9.07 | 1.48749 / 70.2 | element 17 |
| 30 | -24.498 | 1.52 | 1.801 / 35 | element 18 |
| 31 | -569.768 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -1.87017E-06 | 4.30515E-09 | -2.20373E-11 | 5.73701E-14 | -4.03876E-17 |
| 20 | 0 | 1.13609E-06 | -6.20657E-10 | 9.23654E-12 | -1.72976E-14 | 0 |
| 28 | -0.636581 | 1.61737E-06 | 7.30426E-10 | -4.62842E-12 | 3.46015E-16 | -1.12167E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.77 | mm | 0.119 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 61.72 | mm | 0.247 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 93.64 | mm | 0.375 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 89.4 | mm | 0.358 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 13.01 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 307.06 | mm | 1.23 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 106.84 | mm | 0.427 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.03 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 20.6405), `ih_2` (calculated 22.1541): the printed height
  is that without distortion.
