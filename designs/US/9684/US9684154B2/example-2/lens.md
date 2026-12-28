# Zoom lens, 17 elements, 10.3 to 97 mm, f/4.13 to 5.79

- lens: US9684154B2/example-2
- source: US9684154B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 10.3 to 97
- f_number: 4.13 to 5.79
- half_field_deg: 39.34 to 4.54
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zooming optical system, optical apparatus and
method for manufacturing zooming optical system". It has 17 elements and 3 aspheric surfaces. The
focal length is 10.3 to 97 mm at f/4.13 to 5.79, with a half field of 39.34 to 4.54 degrees. The
table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d22 | d25 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 4.12898 | 39.34094 | 2 | 26.10451 | 2.34607 | 7.92894 | 13.549651 |
| 2 | 20 | 4.96138 | 21.0137 | 11.6689 | 13.02302 | 4.05509 | 6.21994 | 19.901655 |
| 3 | 50 | 5.51068 | 8.74331 | 30.95696 | 4.99096 | 5.18708 | 5.08793 | 26.27758 |
| 4 | 97 | 5.79408 | 4.54414 | 41.68937 | 2 | 2.50149 | 7.77351 | 31.335362 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 149.4765 | 1.4 | 1.95 / 29.37 | element 1 |
| 2 | 38.6411 | 6.6 | 1.49782 / 82.57 | element 2 |
| 3 | -351.6316 | 0.1 | air |  |
| 4 | 41.775 | 4.6 | 1.883 / 40.66 | element 3 |
| 5 | 328.2384 | d5 | air |  |
| 6 | 72.4891 | 1 | 1.8061 / 40.97 | element 4 |
| 7 | 7.7391 | 5.85 | air | asphere |
| 8 | -13.9505 | 1 | 1.883 / 40.66 | element 5 |
| 9 | -103.9877 | 0.1 | air |  |
| 10 | 40.8028 | 3.4 | 1.80809 / 22.74 | element 6 |
| 11 | -18.8169 | 0.6 | air |  |
| 12 | -13.4665 | 1 | 1.883 / 40.66 | element 7 |
| 13 | -18.2363 | d13 | air |  |
| 14 | infinity | 1.4 | air | stop |
| 15 | 28.0065 | 1.5 | 2.00069 / 25.46 | element 8 |
| 16 | 17.4484 | 2.9 | 1.49782 / 82.57 | element 9 |
| 17 | -29.2004 | 2 | air |  |
| 18 | 28.1447 | 1.6 | 1.79504 / 28.69 | element 10 |
| 19 | 53.0274 | 0.1 | air |  |
| 20 | 27.5255 | 4.2 | 1.49782 / 82.57 | element 11 |
| 21 | -13.9702 | 2.18 | 2.00069 / 25.46 | element 12 |
| 22 | -20.5898 | d22 | air |  |
| 23 | -13.2794 | 1 | 1.8061 / 40.97 | element 13, asphere |
| 24 | 24.23 | 3.5 | 1.72825 / 28.38 | element 14 |
| 25 | -18.1038 | d25 | air |  |
| 26 | 47.818 | 1.65 | 1.58313 / 59.42 | element 15, asphere |
| 27 | 100.8528 | 0.2 | air |  |
| 28 | 38.0626 | 3.8 | 1.5168 / 63.88 | element 16 |
| 29 | -8.1478 | 1 | 1.954 / 33.46 | element 17 |
| 30 | -52.2418 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.0544 | -7.24873E-05 | -1.38772E-06 | 3.49795E-08 | -9.90184E-10 |
| 23 | -6.031 | -2.134E-04 | 3.25281E-06 | -4.07563E-08 | 2.36604E-10 |
| 26 | -16.0179 | 1.31767E-05 | 1.09725E-06 | -1.09512E-08 | 4.8175E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.54976 | mm | 0.0542 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.34094 deg, position 1 | 7.97 | mm | 0.159 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 20 | mm | 0.08 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.90197 | mm | 0.0796 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 50 | mm | 0.2 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 26.27832 | mm | 0.105 | printed | TABLE-US-00002 or the text next to it |
| f_4 | focal length | position 4 | 97 | mm | 0.388 | printed | TABLE-US-00002 or the text next to it |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 31.33645 | mm | 0.125 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
