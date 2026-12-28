# Zoom lens, 6 elements, 5.293 to 24.012 mm, f/3.04 to 6.21

- lens: US8004772B2/table-50
- source: US8004772B2
- example: Table 50, TABLE-US-00050 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.293 to 24.012
- f_number: 3.04 to 6.21
- half_field_deg: 36.54 to 9.01
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 6 elements and 5 aspheric surfaces. The focal length is 5.293 to 24.012 mm at f/3.04 to 6.21,
with a half field of 36.54 to 9.01 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 5.2926 | 3.04251 | 36.5361 | 14.0464 | 2.636 | 4.7387 | 0.42603 |
| 2 | 11.4781 | 4.88869 | 18.353 | 5.0701 | 11.1355 | 3.1363 | 0.352445 |
| 3 | 24.012 | 6.20669 | 9.0055 | 0.2 | 23.4767 | 2.6861 | 0.388675 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.52694 | 1.06 | 1.8528 / 39 | element 1 |
| 2 | 5.68093 | 1.504 | air | asphere |
| 3 | 8.67288 | 1.75 | 1.99537 / 20.7 | element 2, asphere |
| 4 | 14.381 | d4 | air |  |
| 5 | 4.36525 | 2.5 | 1.80359 / 40.8 | element 3, asphere |
| 6 | -71.54269 | 0.4 | 1.80518 / 25.5 | element 4 |
| 7 | 3.82048 | 0.4769 | air |  |
| 8 | 17.07332 | 1.1441 | 1.7725 / 49.6 | element 5 |
| 9 | -16.77307 | 0.3 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -80.54801 | 1.334 | 1.68863 / 52.8 | element 6, asphere |
| 12 | -11.93863 | d12 | air | asphere |
| 13 | infinity | 0.28 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.34333 | 8.43676E-04 | 3.592E-06 | -3.29172E-06 | 2.85355E-07 | -9.76033E-09 | 1.18324E-10 |
| 3 | 0 | 1.80977E-04 | 4.80208E-06 | -2.19007E-06 | 1.70661E-07 | -5.4978E-09 | 6.36027E-11 |
| 5 | -0.227637 | -3.76705E-04 | 2.78981E-05 | -8.69457E-06 | 6.43727E-07 | 0 | 0 |
| 11 | 0 | -1.52329E-04 | -2.60128E-06 | -7.83396E-07 | 1.95923E-07 | -3.84055E-09 | 0 |
| 12 | 0 | 3.23671E-05 | -1.87291E-05 | 1.47652E-06 | 3.09913E-08 | 7.47159E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.2926 | mm | 0.0212 | printed | TABLE-US-00050 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.426 | mm | 0.006 | printed | TABLE-US-00050 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.5361 deg, position 1 | 3.8 | mm | 0.076 | printed | TABLE-US-00050 or the text next to it |
| f_2 | focal length | position 2 | 11.4781 | mm | 0.0459 | printed | TABLE-US-00050 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.35251 | mm | 0.006 | printed | TABLE-US-00050 or the text next to it |
| f_3 | focal length | position 3 | 24.012 | mm | 0.096 | printed | TABLE-US-00050 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.3888 | mm | 0.012 | printed | TABLE-US-00050 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
