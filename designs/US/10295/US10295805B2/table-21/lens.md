# Zoom lens, 17 elements, 11.29 to 17.62 mm, f/2.8

- lens: US10295805B2/table-21
- source: US10295805B2
- example: Table 21, TABLE-US-00021 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.29 to 17.62
- f_number: 2.8
- half_field_deg: 52.6 to 38.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zooming optical system". It has 17 elements and
3 aspheric surfaces. The focal length is 11.29 to 17.62 mm at f/2.8, with a half field of 52.6 to
38.6 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d12 | d17 | d21 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 11.29 | 2.8 | 52.6 | 13.152 | 5.514 | 6.876 | 36.717469 |
| 2 | 14.03 | 2.8 | 45.4 | 7.031 | 9.171 | 3.937 | 41.101315 |
| 3 | 17.62 | 2.8 | 38.6 | 1.712 | 11.778 | 0.989 | 48.221731 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.138 | 1.91 | 1.74649 / 51.7 | element 1 |
| 2 | 25.541 | 0.18 | air |  |
| 3 | 24.617 | 3 | 1.52538 / 56.3 | element 2 |
| 4 | 12.994 | 6.408 | air | asphere |
| 5 | 24.619 | 1.7 | 1.816 / 46.6 | element 3 |
| 6 | 15.043 | 8.527 | air |  |
| 7 | -33.246 | 1.006 | 1.81 / 46.5 | element 4 |
| 8 | 18.703 | 4.929 | 1.54 / 46 | element 5 |
| 9 | 259.129 | 0.5 | air |  |
| 10 | 32.222 | 9.18 | 1.54018 / 47.3 | element 6 |
| 11 | -16.233 | 1.2 | 1.804 / 46.6 | element 7 |
| 12 | -36.494 | d12 | air |  |
| 13 | 35.666 | 1 | 1.85 / 28.4 | element 8 |
| 14 | 18.999 | 4.78 | 1.6 / 38.5 | element 9 |
| 15 | -68.298 | 4.881 | air |  |
| 16 | 76.994 | 2.58 | 1.60342 / 38 | element 10 |
| 17 | -123.191 | d17 | air |  |
| 18 | infinity | 2.861 | air | stop |
| 19 | -35.715 | 1.22 | 1.804 / 46.6 | element 11 |
| 20 | 23.114 | 3.013 | 1.84666 / 23.8 | element 12 |
| 21 | 118.817 | d21 | air |  |
| 22 | 26.463 | 6.224 | 1.497 / 81.6 | element 13 |
| 23 | -27.281 | 0.25 | air | asphere |
| 24 | -95.033 | 0.2 | 1.52972 / 42.7 | element 14, asphere |
| 25 | -85.453 | 1.2 | 1.9165 / 31.6 | element 15 |
| 26 | 21.052 | 6.392 | 1.497 / 81.6 | element 16 |
| 27 | -75.84 | 0.15 | air |  |
| 28 | 64.56 | 6.759 | 1.497 / 81.6 | element 17 |
| 29 | -30.148 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -1 | 8.24E-06 | -5.831E-08 | 1.814E-10 | -1.351E-12 | 1.753E-15 |
| 23 | 0 | 3.195E-05 | -1.829E-07 | -6.981E-11 | 4.274E-12 | 0 |
| 24 | 0 | 9.289E-07 | -1.595E-07 | -3.974E-10 | 7.327E-12 | -1.026E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.29 | mm | 0.0452 | printed | TABLE-US-00021 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 36.72 | mm | 0.147 | printed | TABLE-US-00021 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 52.6 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00021 or the text next to it |
| f_2 | focal length | position 2 | 14.03 | mm | 0.0561 | printed | TABLE-US-00021 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 41.1 | mm | 0.164 | printed | TABLE-US-00021 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 45.4 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00021 or the text next to it |
| f_3 | focal length | position 3 | 17.62 | mm | 0.0705 | printed | TABLE-US-00021 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 48.23 | mm | 0.193 | printed | TABLE-US-00021 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 38.6 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
