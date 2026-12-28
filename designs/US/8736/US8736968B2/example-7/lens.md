# Zoom lens, 20 elements, 28.8 to 292 mm, f/3.6 to 6

- lens: US8736968B2/example-7
- source: US8736968B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 292
- f_number: 3.6 to 6
- half_field_deg: 38.3 to 4.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus having same, and
method of manufacturing zoom lens". It has 20 elements and 3 aspheric surfaces. The focal length is
28.8 to 292 mm at f/3.6 to 6, with a half field of 38.3 to 4.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d23 | d28 | d35 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.6 | 38.3 | 2.025 | 29.61 | 2.683 | 7.07 | 38.460254 |
| 2 | 95.2 | 5.5 | 12.25 | 37.999 | 13.247 | 7.326 | 2.427 | 61.652381 |
| 3 | 292 | 6 | 4.1 | 65.479 | 1.208 | 8.459 | 1.293 | 76.606357 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 138.8204 | 1 | 1.85026 / 32.35 | element 1 |
| 2 | 69.6255 | 9.9 | 1.49782 / 82.52 | element 2 |
| 3 | -1121.4726 | 0.1 | air |  |
| 4 | 66.5234 | 6.5 | 1.603 / 65.47 | element 3 |
| 5 | 364.228 | d5 | air |  |
| 6 | 77.5565 | 0.101 | 1.55389 / 38.09 | element 4, asphere |
| 7 | 69.1985 | 1.003 | 1.804 / 46.58 | element 5 |
| 8 | 17.7505 | 7.303 | air |  |
| 9 | -45.2772 | 1 | 1.816 / 46.63 | element 6 |
| 10 | 64.3914 | 0.149 | air |  |
| 11 | 34.694 | 4.7 | 1.84666 / 23.77 | element 7 |
| 12 | -46.1405 | 1.178 | air |  |
| 13 | -27.3129 | 1 | 1.816 / 46.63 | element 8 |
| 14 | -2388.7913 | d14 | air |  |
| 15 | infinity | 0.5 | air | stop |
| 16 | 240.3547 | 2.7 | 1.618 / 63.38 | element 9 |
| 17 | -48.3097 | 0.1 | air |  |
| 18 | 32.2344 | 4 | 1.603 / 65.47 | element 10 |
| 19 | -65.8684 | 1 | 1.85026 / 32.35 | element 11 |
| 20 | 163.3971 | 0.3 | air |  |
| 21 | 28.9156 | 1.5 | 1.85026 / 32.35 | element 12 |
| 22 | 16.0863 | 5.7 | 1.5168 / 64.12 | element 13 |
| 23 | -90.6196 | d23 | air |  |
| 24 | -353.6058 | 1 | 1.7725 / 49.61 | element 14 |
| 25 | 13.7394 | 2.967 | 1.801 / 34.96 | element 15 |
| 26 | 49.7586 | 5.375 | air |  |
| 27 | -18.4961 | 1 | 1.72916 / 54.66 | element 16, asphere |
| 28 | -30.5221 | d28 | air |  |
| 29 | 258.3375 | 5.299 | 1.5168 / 64.12 | element 17 |
| 30 | -21.7751 | 0.1 | air |  |
| 31 | 71.6589 | 6.791 | 1.51823 / 58.89 | element 18 |
| 32 | -19.3953 | 1 | 1.816 / 46.63 | element 19 |
| 33 | -37.156 | 1.917 | air |  |
| 34 | -22.1994 | 1 | 1.79668 / 45.34 | element 20, asphere |
| 35 | -69.8232 | d35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 3.881 | 5.5213E-07 | -3.4799E-09 | -1.0831E-11 | 8.3083E-14 |
| 27 | -0.3867 | 3.3743E-06 | 1.0271E-08 | 0 | 0 |
| 34 | -0.1912 | -6.7721E-06 | 1.472E-08 | -2.0115E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.462 | mm | 0.154 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.3 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 95.2 | mm | 0.381 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 61.654 | mm | 0.247 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 12.25 deg, position 2 | 21.6 | mm | 0.432 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 292 | mm | 1.17 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 76.605 | mm | 0.306 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.1 deg, position 3 | 21.6 | mm | 0.432 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
