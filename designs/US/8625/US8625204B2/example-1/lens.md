# Zoom lens, 8 elements, 5.12 to 39.01 mm, f/3.33 to 6.3

- lens: US8625204B2/example-1
- source: US8625204B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.12 to 39.01
- f_number: 3.33 to 6.3
- half_field_deg: 33.04 to 5.67
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the zoom lens". It has 8 elements and 3 aspheric surfaces. The focal length is 5.12 to
39.01 mm at f/3.33 to 6.3, with a half field of 33.04 to 5.67 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 5.12 | 3.33 | 33.04 | 0.3 | 19.2 | 5.69 | 4.37 |
| 2 | 6.6 | 3.57 | 28.39 | 1.68 | 14.5 | 5.35 | 5.68 |
| 3 | 39.01 | 6.3 | 5.67 | 16.35 | 0.97 | 16.7 | 6.93 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.145 | 0.5 | 1.92286 / 18.9 | element 1 |
| 2 | 16.357 | 2.1 | 1.7725 / 49.6 | element 2 |
| 3 | 91.251 | d3 | air |  |
| 4 | 107.994 | 0.3 | 1.80604 / 40.8 | element 3 |
| 5 | 6.248 | 3.11 | air | asphere |
| 6 | -24.577 | 0.4 | 1.7725 / 49.6 | element 4 |
| 7 | 37.208 | 0.1 | air |  |
| 8 | 12.545 | 1.37 | 1.95906 / 17.5 | element 5 |
| 9 | 38.533 | d9 | air |  |
| 10 | infinity | -0.4 | air | stop |
| 11 | 4.438 | 1.56 | 1.58313 / 59.4 | element 6, asphere |
| 12 | -61.644 | 0.2 | air | asphere |
| 13 | 4.597 | 0.4 | 1.94595 / 18 | element 7 |
| 14 | 3.26 | 1.4 | air |  |
| 15 | infinity | d15 | air |  |
| 16 | 17.989 | 1.1 | 1.51633 / 64.1 | element 8 |
| 17 | -286.294 | d17 | air |  |
| 18 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 19 | infinity | 0.97 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | 2.11455E-05 | 1.11207E-06 | -4.97616E-08 |
| 11 | -1.01603 | 7.1163E-04 | -2.05335E-05 | 1.06051E-06 |
| 12 | -1042.72 | -1.51387E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.12 | mm | 0.0205 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.97 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.04 deg, position 1 | 3.33 | mm | 0.0666 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 6.6 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.97 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 28.39 deg, position 2 | 3.56 | mm | 0.0712 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 39.01 | mm | 0.156 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.97 | mm | 0.0195 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.67 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 2.91433), `ih_2` (calculated 3.26344): the printed height
  is that without distortion.
- **Doubtful value** `bf_2` (calculated 0.982031): printed BF 0.97, the rounded table spaces give a
  paraxial focus of 0.982.
- **Doubtful value** `bf_3` (calculated 1.0017): printed BF 0.97, the rounded table spaces give
  1.002.
