# Zoom lens, 9 elements, 18.54 to 53.93 mm, f/3.58 to 5.88

- lens: US8854504B2/example-2
- source: US8854504B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.54 to 53.93
- f_number: 3.58 to 5.88
- half_field_deg: 36.38 to 14.21
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 9 elements and 3 aspheric surfaces. The focal length is 18.54 to 53.93 mm at
f/3.58 to 5.88, with a half field of 36.38 to 14.21 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d8 | d12 | d14 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.54 | 3.58 | 36.38 | 22.96 | 6 | 4.54 | 12.05 | 18.99 |
| 2 | 30.52 | 4.3 | 24.11 | 9.92 | 5.6 | 8.47 | 8.11 | 29.45 |
| 3 | 53.93 | 5.88 | 14.21 | 1.37 | 6.13 | 14.43 | 2.15 | 48.9 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.527 | 1.3 | 1.8 / 29.8 | element 1 |
| 2 | 13.443 | 5.86 | air |  |
| 3 | -79.22 | 1.1 | 1.816 / 46.6 | element 2 |
| 4 | 31.267 | 0.1 | air |  |
| 5 | 23.219 | 2.5 | 1.94595 / 18 | element 3 |
| 6 | 73.83 | d6 | air |  |
| 7 | 32.036 | 1.73 | 1.58313 / 59.4 | element 4, asphere |
| 8 | 620.065 | d8 | air |  |
| 9 | 21.62 | 0.8 | 1.84666 / 23.9 | element 5 |
| 10 | 13.082 | 4.58 | 1.60311 / 60.6 | element 6 |
| 11 | -41.541 | 1.5 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -405.155 | 1.8 | 1.58913 / 61.2 | element 7 |
| 14 | 32.023 | d14 | air | asphere |
| 15 | -82.084 | 1.2 | 1.58306 / 30.2 | element 8 |
| 16 | -116.465 | 0.37 | air | asphere |
| 17 | 20.131 | 2.63 | 1.48749 / 70.2 | element 9 |
| 18 | 36.983 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -1.47179E-05 | -2.29373E-08 | -1.09333E-11 | 0 |
| 14 | 0 | 1.00286E-06 | 6.22186E-08 | -1.60037E-10 | 0 |
| 16 | 0 | 4.18277E-05 | 1.87229E-07 | -1.01269E-09 | 9.38284E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.54 | mm | 0.0742 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 18.99 | mm | 0.076 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.38 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 30.52 | mm | 0.122 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 29.45 | mm | 0.118 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.11 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 53.93 | mm | 0.216 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 48.9 | mm | 0.196 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.21 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 12.4585), `ih_2` (calculated 13.3454): the printed height
  is that without distortion.
