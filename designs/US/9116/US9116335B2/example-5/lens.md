# Zoom lens, 8 elements, 5.15 to 39.85 mm, f/3.07 to 7.05

- lens: US9116335B2/example-5
- source: US9116335B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.15 to 39.85
- f_number: 3.07 to 7.05
- half_field_deg: 32.45 to 5.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 8 elements and 5 aspheric surfaces. The focal length is 5.15 to 39.85 mm
at f/3.07 to 7.05, with a half field of 32.45 to 5.55 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 5.15 | 3.07 | 32.45 | 0.35 | 12.33 | 5.55 | 2.88 |
| 2 | 12.2 | 3.77 | 17.46 | 4.73 | 5.17 | 7.2 | 4.96 |
| 3 | 39.85 | 7.05 | 5.55 | 7.67 | 0.4 | 25.64 | 2.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.359 | 0.5 | 1.92286 / 18.9 | element 1 |
| 2 | 10.149 | 2.68 | 1.788 / 47.4 | element 2 |
| 3 | 59.994 | d3 | air |  |
| 4 | 53.592 | 0.3 | 1.7725 / 49.6 | element 3 |
| 5 | 4.719 | 2.42 | air |  |
| 6 | -11.137 | 0.3 | 1.7725 / 49.6 | element 4 |
| 7 | 19.262 | 0.05 | air |  |
| 8 | 9.131 | 1.26 | 1.6355 / 23.9 | element 5, asphere |
| 9 | -32.311 | d9 | air | asphere |
| 10 | 4.091 | 1.36 | 1.6935 / 53.2 | element 6, asphere |
| 11 | -21.689 | 0.18 | air |  |
| 12 | infinity | 0.14 | air | stop |
| 13 | 12.147 | 0.31 | 1.6355 / 23.9 | element 7, asphere |
| 14 | 3.497 | d14 | air | asphere |
| 15 | 12.888 | 1.58 | 1.60311 / 60.6 | element 8 |
| 16 | -2000 | d16 | air |  |
| 17 | infinity | 1 | 1.51633 / 64.1 |  |
| 18 | infinity | 2.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | -0.0331479 | -1.01862E-04 | 1.20706E-05 | -7.9862E-07 | 0 | 0 |
| 9 | 4.32897 | 6.11365E-05 | 1.21353E-05 | -1.40008E-07 | -4.54412E-08 | 1.35595E-09 |
| 10 | -1.3306 | 1.36298E-03 | -9.758E-06 | -1.11354E-05 | 0 | 0 |
| 13 | -0.00667609 | -7.05452E-04 | 2.25273E-04 | 1.08719E-05 | 6.84642E-06 | -9.44432E-07 |
| 14 | -0.29801 | 1.93189E-03 | 3.72628E-04 | 4.77425E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.45 deg, position 1 | 3.27 | mm | 0.0654 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 12.2 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.46 deg, position 2 | 3.84 | mm | 0.0768 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 39.85 | mm | 0.159 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.55 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, back
  focus.
- **Doubtful values** `ih_1` (calculated 2.87955), `ih_2` (calculated 3.76048): the printed height
  is that without distortion.
