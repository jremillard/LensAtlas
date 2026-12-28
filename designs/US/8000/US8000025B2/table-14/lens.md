# Zoom lens, 11 elements, 4.299 to 47.396 mm, f/3.28 to 5.13

- lens: US8000025B2/table-14
- source: US8000025B2
- example: Table 14, TABLE-US-00014 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.299 to 47.396
- f_number: 3.28 to 5.13
- half_field_deg: 42.03 to 4.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 11 elements and 4 aspheric surfaces. The focal length is 4.299 to 47.396 mm at f/3.28 to
5.13, with a half field of 42.03 to 4.27 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d19 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.2986 | 3.28208 | 42.0251 | 0.305 | 15.5017 | 3.8901 | 3.6538 | 0.874071 |
| 2 | 13.8551 | 4.2453 | 14.6001 | 8.8771 | 5.0021 | 3.686 | 8.5042 | 0.86173 |
| 3 | 47.3961 | 5.13352 | 4.2709 | 18.0441 | 1.24 | 12.7948 | 2.9441 | 0.874292 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.834 | 0.75 | 1.84666 / 23.8 | element 1 |
| 2 | 19.106 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 19.106 | 2.85 | 1.497 / 81.6 | element 3 |
| 4 | 101.864 | 0.15 | air |  |
| 5 | 20.12 | 2.179 | 1.72916 / 54.7 | element 4 |
| 6 | 67.88 | d6 | air |  |
| 7 | 48.573 | 0.4 | 1.883 / 40.8 | element 5 |
| 8 | 5.258 | 2.883 | air |  |
| 9 | -30.097 | 0.4 | 1.7859 / 43.9 | element 6 |
| 10 | 11.972 | 0.464 | air |  |
| 11 | 10.02 | 1.389 | 1.94595 / 18 | element 7 |
| 12 | 45.193 | d12 | air |  |
| 13 | infinity | 0.3 | air | stop |
| 14 | 4.072 | 1.854 | 1.51835 / 70.3 | element 8, asphere |
| 15 | -14.78 | 1.106 | air | asphere |
| 16 | 10.461 | 0.4 | 1.80518 / 25.5 | element 9 |
| 17 | 3.453 | 0.45 | air |  |
| 18 | 4.629 | 1.001 | 1.60342 / 38 | element 10 |
| 19 | 7.268 | d19 | air |  |
| 20 | 12.443 | 1.577 | 1.51835 / 70.3 | element 11, asphere |
| 21 | -178.174 | d21 | air | asphere |
| 22 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 14 | 0 | -8.24968E-04 | -1.09073E-06 | 2.17711E-05 | -5.02279E-06 | 2.35314E-07 | 1.63202E-07 | -1.54658E-08 |
| 15 | 0 | 1.49679E-03 | 1.3124E-04 | 1.4607E-06 | -1.18079E-06 | -9.13721E-08 | 2.62896E-07 | -2.45633E-08 |
| 20 | 0 | -7.69541E-04 | 7.69065E-05 | -1.40933E-05 | 9.19495E-07 | -1.81967E-08 | -1.78801E-09 | 7.53515E-11 |
| 21 | 0 | -7.47072E-04 | 4.18687E-05 | -9.53545E-06 | 6.77844E-07 | -2.96255E-08 | 8.034E-11 | 2.04568E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.2986 | mm | 0.0172 | printed | TABLE-US-00014 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.8741 | mm | 0.006 | printed | TABLE-US-00014 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.0251 deg, position 1 | 3.4 | mm | 0.068 | printed | TABLE-US-00014 or the text next to it |
| f_2 | focal length | position 2 | 13.8551 | mm | 0.0554 | printed | TABLE-US-00014 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.86181 | mm | 0.00693 | printed | TABLE-US-00014 or the text next to it |
| f_3 | focal length | position 3 | 47.3961 | mm | 0.19 | printed | TABLE-US-00014 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.87475 | mm | 0.0237 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
