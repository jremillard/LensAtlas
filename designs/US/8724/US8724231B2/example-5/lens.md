# Zoom lens, 12 elements, 5.41 to 86.55 mm, f/3.07 to 5.75

- lens: US8724231B2/example-5
- source: US8724231B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.41 to 86.55
- f_number: 3.07 to 5.75
- half_field_deg: 32.53 to 2.28
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 12 elements and 4 aspheric surfaces. The focal length is 5.41 to 86.55 mm at
f/3.07 to 5.75, with a half field of 32.53 to 2.28 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d5 | d12 | d20 | d22 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.41 | 3.07 | 32.53 | 0.45 | 0.6 | 21.31 | 5.69 | 1 | 2.3 | 2.217963 |
| 2 | 23.69 | 4.43 | 8.29 | 0.8 | 10.84 | 7.45 | 8.24 | 5.97 | 8.58 | 2.225681 |
| 3 | 86.55 | 5.75 | 2.28 | 0.91 | 17.14 | 4.3 | 6.56 | 17.13 | 2.13 | 2.290582 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.115 | 1.1 | 1.84666 / 23.8 | element 1 |
| 2 | 22.601 | 5.01 | 1.497 / 81.5 | element 2 |
| 3 | -639.469 | d3 | air |  |
| 4 | 22.411 | 3.31 | 1.7725 / 49.6 | element 3 |
| 5 | 96.137 | d5 | air |  |
| 6 | 121.669 | 1.05 | 1.84954 / 40.1 | element 4 |
| 7 | 8.387 | 3.09 | air | asphere |
| 8 | -13.033 | 0.6 | 1.883 / 40.8 | element 5 |
| 9 | 8.611 | 0.1 | air |  |
| 10 | 9.163 | 2.11 | 1.94595 / 18 | element 6 |
| 11 | 293.593 | 4.8 | air |  |
| 12 | infinity | d12 | air |  |
| 13 | 7.266 | 3.67 | 1.55332 / 71.7 | element 7, asphere |
| 14 | -530.318 | 1 | air | asphere |
| 15 | infinity | 1 | air | stop |
| 16 | 9.58 | 0.6 | 1.84666 / 23.8 | element 8 |
| 17 | 5.742 | 1.45 | air |  |
| 18 | 10.456 | 3.47 | 1.56732 / 42.8 | element 9 |
| 19 | -9.352 | 0.6 | 1.8061 / 33.3 | element 10 |
| 20 | -35.445 | d20 | air |  |
| 21 | -15.12 | 0.7 | 1.7725 / 49.6 | element 11 |
| 22 | 118.961 | d22 | air |  |
| 23 | 12.808 | 3.49 | 1.48749 / 70.2 | element 12, asphere |
| 24 | -18.982 | d24 | air |  |
| 25 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0.0250717 | -1.20472E-06 | -6.57466E-06 | 3.87504E-07 | -9.80177E-09 |
| 13 | -0.362944 | -9.47829E-05 | -1.02524E-06 | -1.04732E-08 | 0 |
| 14 | 0 | -9.61549E-07 | 0 | 0 | 0 |
| 23 | 0 | -9.18726E-05 | 4.92067E-07 | -1.16408E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.41 | mm | 0.0216 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.22 | mm | 0.00888 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.53 deg, position 1 | 3.45 | mm | 0.069 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 23.69 | mm | 0.0948 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.22 | mm | 0.0118 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.29 deg, position 2 | 3.45 | mm | 0.069 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 86.55 | mm | 0.346 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.22 | mm | 0.0433 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.28 deg, position 3 | 3.45 | mm | 0.069 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 3.08164): the printed height is that without distortion.
- **Doubtful value** `bf_3` (calculated 2.29058): printed BF 2.22 is constant over zoom; the table's
  paraxial focus is 2.291.
