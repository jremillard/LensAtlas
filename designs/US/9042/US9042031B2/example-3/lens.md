# Zoom lens, 13 elements, 4.61 to 52.91 mm, f/3 to 6.06

- lens: US9042031B2/example-3
- source: US9042031B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.61 to 52.91
- f_number: 3 to 6.06
- half_field_deg: 35.87 to 4.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 13 elements and 4 aspheric surfaces. The focal length is 4.61 to 52.91 mm at f/3
to 6.06, with a half field of 35.87 to 4.19 degrees. The table gives 3 positions.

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
| 1 | 4.61 | 3 | 35.87 | 0.83 | 6.04 | 13.19 | 1.11 | 4.83 | 8.56 | 0.496838 |
| 2 | 28.64 | 5.38 | 7.71 | 16.09 | 1.74 | 2.12 | 12.18 | 10.31 | 3.08 | 0.526574 |
| 3 | 52.91 | 6.06 | 4.19 | 20.87 | 0.79 | 0.3 | 13.99 | 11.49 | 1.9 | 0.554805 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.211 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 18.915 | 3.8 | 1.48749 / 70.2 | element 2 |
| 3 | 61.786 | 0.1 | air |  |
| 4 | 22.255 | 2.5 | 1.804 / 46.6 | element 3 |
| 5 | 68.349 | d5 | air |  |
| 6 | 124.117 | 1.1 | 1.864 / 40.6 | element 4 |
| 7 | 6.12 | 3.69 | air | asphere |
| 8 | -12.724 | 0.6 | 1.883 / 40.8 | element 5 |
| 9 | 31.914 | 0.1 | air |  |
| 10 | 19.146 | 2.2 | 1.92286 / 18.9 | element 6 |
| 11 | -25.465 | d11 | air |  |
| 12 | infinity | 8.3 | 1.834 / 37.2 |  |
| 13 | infinity | 0.65 | air |  |
| 14 | -32.304 | 0.65 | 1.7725 / 49.6 | element 7 |
| 15 | -71.317 | d15 | air |  |
| 16 | 9.698 | 2 | 1.55332 / 71.7 | element 8, asphere |
| 17 | -34.923 | 1.05 | air | asphere |
| 18 | infinity | 1.05 | air | stop |
| 19 | 11.96 | 0.6 | 1.84666 / 23.8 | element 9 |
| 20 | 7.799 | 1.73 | air |  |
| 21 | 14.439 | 2.3 | 1.48749 / 70.2 | element 10 |
| 22 | -8.615 | 0.6 | 1.883 / 40.8 | element 11 |
| 23 | -13.793 | d23 | air |  |
| 24 | -26.877 | 0.8 | 1.60311 / 60.6 | element 12 |
| 25 | 14.902 | d25 | air |  |
| 26 | 16.023 | 2.8 | 1.48749 / 70.2 | element 13, asphere |
| 27 | -13.562 | d27 | air |  |
| 28 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 29 | infinity | 1.6 | air |  |
| 30 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -7.7758E-05 | -5.36969E-06 | 1.98554E-07 | -7.94713E-09 |
| 16 | -0.170486 | -6.91831E-05 | -2.288E-06 | 2.08666E-08 | 0 |
| 17 | -49.2141 | -5.60099E-05 | 0 | 0 | 0 |
| 26 | 0 | -1.27581E-04 | -4.76135E-08 | -3.49285E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.61 | mm | 0.0184 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.87 deg, position 1 | 3.33 | mm | 0.0666 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 28.64 | mm | 0.115 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 7.71 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 52.91 | mm | 0.212 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.19 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.94397): the printed height is that without distortion.
- **Doubtful value** `bf_3` (calculated 0.554805): printed BF 0.50, table gives paraxial focus 0.555
  at the tele end (sensitive to rounding of the variable spaces and radii).
