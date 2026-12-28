# Zoom lens, 13 elements, 4.4 to 125.97 mm, f/3.5 to 6.1

- lens: US8941925B2/table-17
- source: US8941925B2
- example: Table 17, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.4 to 125.97
- f_number: 3.5 to 6.1
- half_field_deg: 41.4 to 1.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system". It has 13 elements and 8
aspheric surfaces. The focal length is 4.4 to 125.97 mm at f/3.5 to 6.1, with a half field of 41.4
to 1.8 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d23 | d25 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.4 | 3.5 | 41.4 | 0.5 | 28.127 | 2.216 | 2.308 | 3 | 1.133214 |
| 2 | 23.54 | 5.7 | 9.3 | 20.222 | 11.144 | 2.092 | 3.822 | 11.465 | 1.141551 |
| 3 | 125.97 | 6.1 | 1.8 | 34.728 | 0.5 | 2 | 10.658 | 6.997 | 1.144407 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.127 | 1.4 | 1.91082 / 35.2 | element 1 |
| 2 | 28.427 | 4.145 | 1.437 / 95.1 | element 2 |
| 3 | -295.287 | 0.1 | air |  |
| 4 | 27.741 | 3.188 | 1.497 / 81.6 | element 3 |
| 5 | 167.781 | d5 | air |  |
| 6 | -347.569 | 1 | 1.883 / 40.8 | element 4 |
| 7 | 5.631 | 3.223 | air |  |
| 8 | -20.11 | 0.8 | 1.80139 / 45.5 | element 5, asphere |
| 9 | 32.428 | 0.1 | air | asphere |
| 10 | 21.246 | 1.903 | 1.92286 / 20.9 | element 6 |
| 11 | -35.676 | d11 | air |  |
| 12 | infinity | 0 | air | stop |
| 13 | 6.175 | 3.65 | 1.58913 / 61.2 | element 7, asphere |
| 14 | -12.377 | 0.1 | air | asphere |
| 15 | 37.49 | 2.044 | 1.59282 / 68.6 | element 8 |
| 16 | -7.898 | 0.5 | 1.883 / 40.8 | element 9 |
| 17 | 5.079 | 0.177 | air |  |
| 18 | 6.063 | 2.296 | 1.437 / 95.1 | element 10 |
| 19 | -7.712 | d19 | air |  |
| 20 | 1117.352 | 0.5 | 1.83481 / 42.7 | element 11 |
| 21 | 6.747 | 0.1 | air |  |
| 22 | 8.643 | 1.174 | 1.82115 / 24.1 | element 12, asphere |
| 23 | 22.452 | d23 | air | asphere |
| 24 | 14.7 | 1.285 | 1.54358 / 55.7 | element 13, asphere |
| 25 | 32.34 | d25 | air | asphere |
| 26 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -4.379E-04 | 2.739E-05 | -6.431E-07 | 0 |
| 9 | 0 | -5.677E-04 | 2.33E-05 | -6.858E-07 | 0 |
| 13 | -1 | 4.327E-06 | -6.376E-07 | -1.742E-07 | -6.569E-08 |
| 14 | 0 | 2.375E-04 | -3.033E-06 | -1.84E-06 | 0 |
| 22 | 0 | -5.517E-04 | -7.009E-06 | 4.718E-07 | 0 |
| 23 | 0 | -8E-04 | -4.699E-06 | -5.869E-07 | 0 |
| 24 | 0 | -9.263E-04 | -3.292E-05 | -7.583E-07 | -1.009E-07 |
| 25 | 0 | -1.2E-03 | -2.441E-05 | -2.053E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4 | mm | 0.051 | printed | TABLE-US-00017 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.13 | mm | 0.006 | printed | TABLE-US-00017 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.4 deg, position 1 | 3.66 | mm | 0.0732 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 23.54 | mm | 0.0942 | printed | TABLE-US-00017 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.14 | mm | 0.0118 | printed | TABLE-US-00017 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.3 deg, position 2 | 3.85 | mm | 0.077 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 125.97 | mm | 0.504 | printed | TABLE-US-00017 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.14 | mm | 0.063 | printed | TABLE-US-00017 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.8 deg, position 3 | 3.85 | mm | 0.077 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 3.33616): the printed height may be that of the image
  sensor, or a rounded field angle.
