# Zoom lens, 13 elements, 5.15 to 58.5 mm, f/3.5 to 6.08

- lens: US8928989B2/example-5
- source: US8928989B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.15 to 58.5
- f_number: 3.5 to 6.08
- half_field_deg: 33.19 to 3.79
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with zoom lens". It has 13 elements and 4 aspheric surfaces. The focal length is 5.15 to 58.5 mm at
f/3.5 to 6.08, with a half field of 33.19 to 3.79 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d23 | d25 | d27 | d31 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.15 | 3.5 | 33.19 | 0.45 | 6.9 | 14.4 | 2.85 | 6.6 | 7.36 | 0.501678 |
| 2 | 25.24 | 5 | 8.73 | 11.32 | 0.6 | 3.46 | 13.79 | 3.42 | 10.53 | 0.516529 |
| 3 | 58.5 | 6.08 | 3.79 | 16.31 | 0.54 | 0.99 | 16.27 | 9.14 | 4.81 | 0.51676 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.843 | 0.85 | 1.84666 / 23.9 | element 1 |
| 2 | 20.695 | 4.1 | 1.497 / 81.5 | element 2 |
| 3 | 340.774 | 0.05 | air |  |
| 4 | 21.627 | 2.1 | 1.7725 / 49.6 | element 3 |
| 5 | 95.579 | d5 | air |  |
| 6 | 116.727 | 0.7 | 1.85135 / 40.1 | element 4 |
| 7 | 6.544 | 3.8 | air | asphere |
| 8 | -12.399 | 0.4 | 1.883 / 40.8 | element 5 |
| 9 | 48.287 | 0.15 | air |  |
| 10 | 22.001 | 1.75 | 1.95906 / 17.5 | element 6 |
| 11 | -34.573 | d11 | air |  |
| 12 | infinity | 8.5 | 1.8061 / 33.3 |  |
| 13 | infinity | 1 | air |  |
| 14 | -14.062 | 0.5 | 1.48749 / 70.2 | element 7 |
| 15 | -25.033 | d15 | air |  |
| 16 | 8.378 | 1.9 | 1.55332 / 71.7 | element 8, asphere |
| 17 | -67.218 | 0.8 | air | asphere |
| 18 | infinity | 1 | air | stop |
| 19 | 10.573 | 0.6 | 1.90366 / 31.3 | element 9 |
| 20 | 6.873 | 1.4 | air |  |
| 21 | 23.129 | 2.7 | 1.58313 / 59.4 | element 10, asphere |
| 22 | -6.057 | 0.5 | 1.8061 / 40.9 | element 11 |
| 23 | -15.031 | d23 | air |  |
| 24 | -33.088 | 0.5 | 1.53172 / 48.8 | element 12 |
| 25 | 33.088 | d25 | air |  |
| 26 | 15.811 | 2.1 | 1.48749 / 70.2 | element 13 |
| 27 | -34.307 | d27 | air |  |
| 28 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 29 | infinity | 1.5 | air |  |
| 30 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0.149123 | -9.59483E-05 | -2.72499E-06 | 3.98916E-08 | -3.09588E-09 |
| 16 | -0.491752 | -2.37528E-05 | -1.5851E-06 | 5.38005E-08 | 0 |
| 17 | -247.829 | -2.29333E-05 | 0 | 0 | 0 |
| 21 | 6.87148 | 5.32093E-05 | 1.92409E-06 | -6.46807E-08 | 1.22441E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.19 deg, position 1 | 3.37 | mm | 0.0674 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 25.24 | mm | 0.101 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.73 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 58.5 | mm | 0.234 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.79 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.99547): the printed height is that without distortion.
