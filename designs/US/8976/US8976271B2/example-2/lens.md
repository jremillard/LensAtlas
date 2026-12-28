# Zoom lens, 18 elements, 15.5 to 82 mm, f/3.63 to 5.85

- lens: US8976271B2/example-2
- source: US8976271B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 15.5 to 82
- f_number: 3.63 to 5.85
- half_field_deg: 41.39 to 9.46
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup apparatus".
It has 18 elements and 3 aspheric surfaces. The focal length is 15.5 to 82 mm at f/3.63 to 5.85,
with a half field of 41.39 to 9.46 degrees. The table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d15 | d24 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 15.5 | 3.63 | 41.39 | 2.46 | 21.12 | 9.34 | 35.54 |
| 2 | 23.51 | 4.12 | 30.16 | 11.06 | 14.34 | 7.19 | 42.93 |
| 3 | 54.07 | 5.36 | 14.18 | 27.14 | 5.61 | 4.4 | 60.27 |
| 4 | 82 | 5.85 | 9.46 | 35.19 | 2.4 | 3.81 | 67.07 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 113.657 | 1.9 | 1.84666 / 23.8 | element 1 |
| 2 | 53.183 | 6.88 | 1.618 / 63.4 | element 2 |
| 3 | 523.832 | 0.15 | air |  |
| 4 | 46.041 | 4.39 | 1.804 / 46.6 | element 3 |
| 5 | 119.645 | d5 | air |  |
| 6 | 120.426 | 0.05 | 1.5164 / 52.2 | element 4, asphere |
| 7 | 65.257 | 1.2 | 1.883 / 40.8 | element 5 |
| 8 | 11.378 | 5.8 | air |  |
| 9 | -26.336 | 0.9 | 1.883 / 40.8 | element 6 |
| 10 | 35.376 | 0.15 | air |  |
| 11 | 26.235 | 5.14 | 1.8061 / 33.3 | element 7 |
| 12 | -26.406 | 0.81 | air |  |
| 13 | -17.56 | 0.9 | 1.7725 / 49.6 | element 8 |
| 14 | 113.521 | 2.48 | 1.80518 / 25.4 | element 9 |
| 15 | -32.837 | d15 | air |  |
| 16 | infinity | 0.63 | air | stop |
| 17 | 28.653 | 2.48 | 1.62588 / 35.7 | element 10 |
| 18 | -43.758 | 0.15 | air |  |
| 19 | 57.18 | 2.82 | 1.497 / 81.5 | element 11 |
| 20 | -21.362 | 0.9 | 1.84666 / 23.8 | element 12 |
| 21 | -185.81 | 1.69 | air |  |
| 22 | -39.542 | 1.1 | 1.85135 / 40.1 | element 13, asphere |
| 23 | 23.05 | 1.97 | 1.84666 / 23.8 | element 14 |
| 24 | 149.326 | d24 | air |  |
| 25 | 24.802 | 6.39 | 1.48749 / 70.2 | element 15 |
| 26 | -27.011 | 0.15 | air |  |
| 27 | 54.663 | 6.77 | 1.48749 / 70.2 | element 16 |
| 28 | -16.385 | 1.6 | 1.85006 / 40.2 | element 17 |
| 29 | 151.303 | 1.33 | air | asphere |
| 30 | -74.814 | 3.32 | 1.48749 / 70.2 | element 18 |
| 31 | -26.114 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 3.31871E-05 | -7.17135E-08 | -3.88476E-11 | 8.49129E-13 |
| 22 | 0 | 1.07044E-06 | 1.54939E-07 | -4.61739E-09 | 4.32218E-11 |
| 29 | 0 | 2.30287E-05 | 8.82248E-09 | -7.08911E-11 | -9.36706E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.5 | mm | 0.062 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 35.54 | mm | 0.142 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.39 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 23.51 | mm | 0.094 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 42.93 | mm | 0.172 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 30.16 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 54.07 | mm | 0.216 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 60.27 | mm | 0.241 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.18 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |
| f_4 | focal length | position 4 | 82 | mm | 0.328 | printed | TABLE-US-00002 or the text next to it |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 67.07 | mm | 0.268 | printed | TABLE-US-00002 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 9.46 deg, position 4 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 13.1299): the printed height is that without distortion.
