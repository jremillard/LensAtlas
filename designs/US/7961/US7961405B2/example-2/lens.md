# Zoom lens, 7 elements, 4 to 23.45 mm, f/2.77 to 6.83

- lens: US7961405B2/example-2
- source: US7961405B2
- example: Numerical Example 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4 to 23.45
- f_number: 2.77 to 6.83
- half_field_deg: 36.88 to 9.38
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus including the
same". It has 7 elements and 4 aspheric surfaces. The focal length is 4 to 23.45 mm at f/2.77 to
6.83, with a half field of 36.88 to 9.38 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d13 | d15 |
|---|---|---|---|---|---|---|
| 1 | 4 | 2.77 | 36.88 | 16.23 | 3.28 | 3.2 |
| 2 | 10.94 | 4.46 | 19.5 | 4.08 | 11.29 | 3.12 |
| 3 | 23.45 | 6.83 | 9.38 | 0.35 | 25.53 | 2.96 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -61.685 | 1.05 | 1.84954 / 40.1 | element 1, asphere |
| 2 | 5.583 | 1.69 | air | asphere |
| 3 | 9.252 | 1.7 | 1.92286 / 18.9 | element 2 |
| 4 | 19.812 | d4 | air |  |
| 5 | 5.838 | 1.56 | 1.84954 / 40.1 | element 3, asphere |
| 6 | 63.668 | 0.2 | air |  |
| 7 | 7.781 | 1.1 | 1.6968 / 55.5 | element 4 |
| 8 | -52.713 | 0.4 | 1.80518 / 25.4 | element 5 |
| 9 | 4.016 | 0.82 | air |  |
| 10 | 67.637 | 0.9 | 1.6968 / 55.5 | element 6 |
| 11 | -15.129 | 0.5 | air |  |
| 12 | infinity | 0 | air | stop |
| 13 | infinity | d13 | air |  |
| 14 | 133.955 | 1.7 | 1.6935 / 53.2 | element 7, asphere |
| 15 | -18.619 | d15 | air |  |
| 16 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 17 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 29.917 | 6.18794E-05 | 2.08972E-06 | -4.02488E-08 | 1.98523E-10 |
| 2 | -2.60102 | 1.43378E-03 | -1.99566E-05 | 6.5708E-07 | -1.044E-08 |
| 5 | -0.253141 | -2.83935E-04 | -6.04981E-06 | 2.34633E-07 | -1.61569E-08 |
| 14 | -7456.79 | 2.3697E-04 | -2.67527E-05 | 1.27469E-06 | -2.42672E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.4 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.88 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 10.94 | mm | 0.0438 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.4 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 19.5 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 23.45 | mm | 0.0938 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.4 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 9.38 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 2.57341), `ih_2` (calculated 3.79103): the printed height
  is that without distortion.
