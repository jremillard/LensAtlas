# Zoom lens, 11 elements, 3.6 to 72 mm, f/3.1 to 6.1

- lens: US8243371B2/table-13
- source: US8243371B2
- example: Table 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.6 to 72
- f_number: 3.1 to 6.1
- half_field_deg: 42.1 to 2.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "High zoom-ratio zoom lens system". It has 11
elements and 8 aspheric surfaces. The focal length is 3.6 to 72 mm at f/3.1 to 6.1, with a half
field of 42.1 to 2.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d18 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.6 | 3.1 | 42.1 | 0.42 | 12.454 | 2.5 | 2.483 | 0.512058 |
| 2 | 20 | 5.3 | 8.1 | 15.176 | 4.451 | 9.67 | 5.55 | 0.514924 |
| 3 | 72 | 6.1 | 2.3 | 24.018 | 0.895 | 13.979 | 1.8 | 0.52497 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.187 | 0.78 | 2.001 / 29.1 | element 1 |
| 2 | 19.923 | 0.509 | air |  |
| 3 | 24.518 | 1.902 | 1.4586 / 90.2 | element 2 |
| 4 | 114.018 | 0.1 | air |  |
| 5 | 19.652 | 2.349 | 1.59282 / 68.6 | element 3 |
| 6 | infinity | d6 | air |  |
| 7 | 51.806 | 0.55 | 1.883 / 40.8 | element 4 |
| 8 | 6.191 | 1.782 | air |  |
| 9 | -17.128 | 0.55 | 1.7725 / 49.6 | element 5 |
| 10 | 5.991 | 0.1 | air |  |
| 11 | 5.343 | 1.2 | 2.00178 / 19.3 | element 6, asphere |
| 12 | 13.27 | d12 | air | asphere |
| 13 | infinity | 0.6 | air | stop |
| 14 | 3.906 | 1.36 | 1.497 / 81.6 | element 7, asphere |
| 15 | -10.199 | 0.1 | air | asphere |
| 16 | 3.388 | 1.187 | 1.48749 / 70.4 | element 8 |
| 17 | 6.445 | 0.5 | 1.90366 / 31.3 | element 9 |
| 18 | 2.362 | d18 | air |  |
| 19 | 33.979 | 2.061 | 1.54358 / 55.7 | element 10, asphere |
| 20 | -6.373 | 0.05 | air | asphere |
| 21 | -14.471 | 0.55 | 1.6355 / 23.9 | element 11, asphere |
| 22 | -119.14 | d22 | air | asphere |
| 23 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 24 | infinity | 0.64 | air |  |
| 25 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -1.517E-03 | -3.547E-05 | -5.185E-06 | 0 |
| 12 | 0 | -1.097E-03 | -3.62E-05 | -3.924E-06 | 0 |
| 14 | -1 | -1.976E-04 | 1.778E-04 | -1.979E-05 | 0 |
| 15 | 0 | 5.374E-04 | 2.021E-04 | -2.6E-05 | 0 |
| 19 | 0 | 5.959E-04 | 1.237E-04 | -4.908E-06 | 0 |
| 20 | 0 | 3.829E-03 | -2.139E-04 | 8.703E-06 | -2.327E-07 |
| 21 | 0 | 2.736E-03 | -2.646E-04 | 5.801E-06 | 0 |
| 22 | 0 | 1.607E-03 | -3.303E-04 | 1.924E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.6 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.51 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.1 deg, position 1 | 2.8 | mm | 0.056 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 20 | mm | 0.08 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.51 | mm | 0.01 | printed | TABLE-US-00013 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.1 deg, position 2 | 2.8 | mm | 0.056 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 72 | mm | 0.288 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.51 | mm | 0.036 | printed | TABLE-US-00013 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.3 deg, position 3 | 2.8 | mm | 0.056 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
