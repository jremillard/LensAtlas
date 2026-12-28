# Zoom lens, 14 elements, 4.07 to 4.66 mm, f/3.6 to 3.8

- lens: US8649105B2/example-3
- source: US8649105B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 4.07 to 4.66
- f_number: 3.6 to 3.8
- half_field_deg: 37.36 to 34.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 14 elements and 3 aspheric surfaces. The focal length is 4.07 to 4.66 mm
at f/3.6 to 3.8, with a half field of 37.36 to 34.57 degrees. The table gives 5 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d16 | d24 | d26 | d29 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.07 | 3.6 | 37.36 | 0.4 | 3 | 8.55 | 8.29 | 0.58 | 6.15 | 6.51 |
| 2 | 9.04 | 4.5 | 21.56 | 1.98 | 2 | 4.56 | 3.75 | 9.11 | 9.01 | 3.65 |
| 3 | 38.6 | 5.74 | 5.28 | 16.93 | 0.99 | 1.45 | 1.46 | 14.51 | 8.41 | 4.26 |
| 4 | 26.76 | 5 | 7.6 | 14.39 | 1.09 | 1.54 | 1.54 | 14.33 | 5.88 | 6.79 |
| 5 | 4.66 | 3.8 | 34.57 | 0.4 | 2.8 | 7.99 | 7.27 | 2.16 | 7.06 | 5.61 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.965 | 1.1 | 1.84666 / 23.9 | element 1 |
| 2 | 20.646 | 4.5 | 1.59282 / 68.6 | element 2 |
| 3 | 148.532 | 0.1 | air |  |
| 4 | 23.64 | 2.7 | 1.883 / 40.8 | element 3 |
| 5 | 97.5 | d5 | air |  |
| 6 | 121.445 | 1 | 1.84954 / 40.1 | element 4 |
| 7 | 5.321 | 3.4 | air | asphere |
| 8 | -10.529 | 0.6 | 1.883 / 40.8 | element 5 |
| 9 | 63.694 | 0.1 | air |  |
| 10 | 20.44 | 1.6 | 1.94595 / 18 | element 6 |
| 11 | -25.819 | d11 | air |  |
| 12 | infinity | 8 | 1.834 / 37.2 |  |
| 13 | infinity | 0.7 | air |  |
| 14 | -17.119 | 0.5 | 1.48749 / 70.2 | element 7 |
| 15 | -32.274 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 6.917 | 2.8 | 1.55332 / 71.7 | element 8, asphere |
| 18 | -39.185 | 0.94 | air | asphere |
| 19 | 16.248 | 0.56 | 1.834 / 37.2 | element 9 |
| 20 | 6.106 | 1.08 | air |  |
| 21 | 8.956 | 3.1 | 1.48749 / 70.2 | element 10 |
| 22 | -8.123 | 0.6 | 1.83481 / 42.7 | element 11 |
| 23 | -16.065 | 0.4 | air |  |
| 24 | infinity | d24 | air |  |
| 25 | 43.211 | 0.6 | 1.48749 / 70.2 | element 12 |
| 26 | 9.52 | d26 | air |  |
| 27 | 10.837 | 3.9 | 1.48749 / 70.2 | element 13 |
| 28 | -11.91 | 0.5 | 1.834 / 37.2 | element 14 |
| 29 | -18.581 | d29 | air |  |
| 30 | infinity | 1 | 1.51633 / 64.1 |  |
| 31 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | -0.062115 | -1.25254E-04 | -3.37844E-06 | -8.30551E-08 |
| 17 | -0.518633 | -4.1816E-05 | 3.45532E-07 | 7.52442E-09 |
| 18 | -4.99082 | 8.48305E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.07 | mm | 0.0163 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.17 | mm | 0.0327 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.36 deg, position 1 | 3.11 | mm | 0.0622 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 9.04 | mm | 0.0362 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.31 | mm | 0.0212 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.56 deg, position 2 | 3.57 | mm | 0.0714 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 38.6 | mm | 0.154 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.92 | mm | 0.0237 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.28 deg, position 3 | 3.57 | mm | 0.0714 | printed | TABLE-US-00003 or the text next to it |
| f_4 | focal length | position 4 | 26.76 | mm | 0.107 | printed | TABLE-US-00003 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 8.45 | mm | 0.0338 | printed | TABLE-US-00003 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 7.6 deg, position 4 | 3.57 | mm | 0.0714 | printed | TABLE-US-00003 or the text next to it |
| f_5 | focal length | position 5 | 4.66 | mm | 0.0186 | printed | TABLE-US-00003 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 7.27 | mm | 0.0291 | printed | TABLE-US-00003 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 34.57 deg, position 5 | 3.21 | mm | 0.0642 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 2.73851), `ih_2` (calculated 3.47943), `ih_5` (calculated
  2.89011): the printed height is that without distortion.
- **Doubtful value** `bf_2` (calculated 5.2812): printed BF 5.31 is the sum of the rounded spaces;
  paraxial focus is 5.28.
- **Doubtful value** `bf_3` (calculated 5.88102): printed BF 5.92, paraxial focus from the rounded
  table is 5.88.
