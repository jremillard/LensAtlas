# Zoom lens, 11 elements, 12.22 to 25.67 mm, f/5.16 to 7.07

- lens: US12809137B2/example-17
- source: US12809137B2
- example: Example 17, TABLE-US-00049 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.22 to 25.67
- f_number: 5.16 to 7.07
- half_field_deg: 54.3 to 28.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Variable magnification optical system and
imaging apparatus". It has 11 elements and 7 aspheric surfaces. The focal length is 12.22 to 25.67
mm at f/5.16 to 7.07, with a half field of 54.3 to 28.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d8 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.22 | 5.16 | 54.3 | 19.91 | 4.92 | 0.83 | 6.94 | 16.19 |
| 2 | 17.29 | 5.81 | 39.7 | 8.93 | 3.28 | 2 | 8.36 | 18.06 |
| 3 | 25.67 | 7.07 | 28.6 | 1.88 | 0.24 | 2.79 | 11.68 | 22.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.7167 | 0.9998 | 1.48749 / 70.24 | element 1 |
| 2 | 12.5 | 4.9355 | air |  |
| 3 | 51.2284 | 1.7717 | 1.54436 / 56.03 | element 2, asphere |
| 4 | 11.1388 | 5.2755 | air | asphere |
| 5 | 17.7873 | 3.5871 | 1.66121 / 20.35 | element 3, asphere |
| 6 | 23.5115 | d6 | air | asphere |
| 7 | -23.4204 | 2.341 | 1.54436 / 56.03 | element 4, asphere |
| 8 | -10.6133 | d8 | air | asphere |
| 9 | infinity | 4.03 | air | stop |
| 10 | 11.5345 | 2.7887 | 1.43875 / 94.66 | element 5 |
| 11 | -10.9243 | 0.4837 | 1.883 / 39.22 | element 6 |
| 12 | -649.15 | 2.0179 | air |  |
| 13 | -126.4172 | 2.009 | 1.65412 / 39.68 | element 7 |
| 14 | -11.2655 | 0.0574 | air |  |
| 15 | 106.4768 | 2.3769 | 1.52841 / 76.45 | element 8 |
| 16 | -11.2543 | 0.4999 | 1.72916 / 54.68 | element 9 |
| 17 | -36.2178 | d17 | air | asphere |
| 18 | -89.6103 | 0.4754 | 1.77535 / 50.31 | element 10 |
| 19 | 16.6187 | d19 | air |  |
| 20 | -115.8088 | 1.5264 | 1.5168 / 64.2 | element 11 |
| 21 | -41.1177 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.4217097E-04 | -1.2216001E-06 | 3.1880085E-09 | 0 |
| 4 | 0 | 1.5532071E-04 | 6.0333283E-07 | -1.8864786E-08 | 1.9453327E-11 |
| 5 | 0 | -2.3248836E-04 | -7.6012719E-08 | -7.4608966E-09 | 5.2900039E-11 |
| 6 | 0 | -2.3986047E-04 | -3.1843532E-07 | 5.6916655E-09 | -1.3581954E-11 |
| 7 | 0 | -4.1515322E-04 | -6.2834472E-06 | 3.5115942E-08 | -8.4925832E-09 |
| 8 | 0 | -2.5106257E-04 | -3.9302514E-06 | 2.9342254E-08 | -4.6394777E-09 |
| 17 | 0 | 1.272656E-04 | 8.4938501E-07 | -4.6135685E-09 | 1.9541E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.22 | mm | 0.0489 | printed | TABLE-US-00049 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 16.19 | mm | 0.0648 | printed | TABLE-US-00049 or the text next to it |
| f_2 | focal length | position 2 | 17.29 | mm | 0.0692 | printed | TABLE-US-00049 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 18.06 | mm | 0.0722 | printed | TABLE-US-00049 or the text next to it |
| f_3 | focal length | position 3 | 25.67 | mm | 0.103 | printed | TABLE-US-00049 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 22.5 | mm | 0.09 | printed | TABLE-US-00049 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
