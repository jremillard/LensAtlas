# Zoom lens, 14 elements, 9.27 to 17.46 mm, f/4.12

- lens: US12360349B2/example-1
- source: US12360349B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.27 to 17.46
- f_number: 4.12
- half_field_deg: 63.98 to 51.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 14 elements and 3 aspheric surfaces. The focal length is 9.27 to 17.46 mm at
f/4.12, with a half field of 63.98 to 51.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d16 | d22 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 9.27 | 4.12 | 63.98 | 20.01 | 2.69 | 3.08 | 15.71 |
| 2 | 13.03 | 4.12 | 56.92 | 8.87 | 2.84 | 4.43 | 19.67 |
| 3 | 17.46 | 4.12 | 51.1 | 1.45 | 2.59 | 6.79 | 23 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.063 | 2.9 | 1.804 / 46.6 | element 1, asphere |
| 2 | 26.089 | 5.22 | air | asphere |
| 3 | 30.802 | 1.4 | 2.001 / 29.1 | element 2 |
| 4 | 15.833 | 7.94 | air |  |
| 5 | 74.154 | 1.3 | 1.72916 / 54.7 | element 3 |
| 6 | 17.697 | 5.96 | air |  |
| 7 | -50.904 | 1.3 | 1.497 / 81.5 | element 4 |
| 8 | 19.613 | 0.2 | air |  |
| 9 | 19.629 | 6.63 | 1.64769 / 33.8 | element 5 |
| 10 | -52.032 | d10 | air |  |
| 11 | infinity | 1.27 | air | stop |
| 12 | 15.207 | 1 | 1.98612 / 16.5 | element 6 |
| 13 | 11.273 | 6.7 | 1.51742 / 52.4 | element 7 |
| 14 | -17.526 | 1 | 1.90043 / 37.4 | element 8 |
| 15 | 16.259 | 4.01 | 1.8081 / 22.8 | element 9 |
| 16 | -35.635 | d16 | air |  |
| 17 | 14.359 | 1.2 | 2.0509 / 26.9 | element 10 |
| 18 | 10.914 | 7.82 | 1.497 / 81.5 | element 11 |
| 19 | -56.745 | 0.15 | air |  |
| 20 | 20.172 | 1.2 | 1.95375 / 32.3 | element 12 |
| 21 | 10.293 | 8.27 | 1.43875 / 94.7 | element 13 |
| 22 | 216.278 | d22 | air |  |
| 23 | -44.874 | 1.5 | 2.001 / 29.1 | element 14, asphere |
| 24 | -241.108 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.33902E-05 | 2.91057E-08 | -1.28735E-10 | 2.51334E-13 | -2.33449E-16 | 9.78493E-20 |
| 2 | -2.18793 | 1.80881E-05 | 7.96064E-08 | 1.06798E-10 | -1.71074E-12 | 5.08897E-15 | -4.61662E-18 |
| 23 | 0 | -5.76115E-05 | 1.78402E-08 | -1.18082E-09 | -3.50838E-12 | 8.05514E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.27 | mm | 0.0371 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.71 | mm | 0.0628 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 63.98 deg, position 1 | 19 | mm | 0.38 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 13.03 | mm | 0.0521 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.67 | mm | 0.0787 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 56.92 deg, position 2 | 20 | mm | 0.4 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 17.46 | mm | 0.0698 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 23 | mm | 0.092 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 51.1 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 16.8941), `ih_2` (calculated 19.5605), `ih_3` (calculated
  22.7474): the printed height is that without distortion.
