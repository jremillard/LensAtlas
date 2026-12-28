# Zoom lens, 18 elements, 24.15 to 340 mm, f/3.5 to 6.2

- lens: US9798123B2/table-17
- source: US9798123B2
- example: Table 17, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.15 to 340
- f_number: 3.5 to 6.2
- half_field_deg: 31.4 to 2.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 18 elements
and 2 aspheric surfaces. The focal length is 24.15 to 340 mm at f/3.5 to 6.2, with a half field of
31.4 to 2.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d15 | d23 | d26 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 24.15 | 3.5 | 31.4 | 3.514 | 45.351 | 4.278 | 11.633 | 41.897843 |
| 2 | 99.59 | 5.1 | 8 | 66.509 | 18.529 | 5.255 | 2.831 | 75.994899 |
| 3 | 340 | 6.2 | 2.4 | 104.383 | 2 | 5.378 | 2 | 97.64703 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 259.159 | 2.2 | 1.8515 / 40.8 | element 1 |
| 2 | 87.212 | 8.37 | 1.497 / 81.6 | element 2 |
| 3 | -629.04 | 0.1 | air |  |
| 4 | 84.516 | 6.87 | 1.59522 / 67.7 | element 3 |
| 5 | 629.551 | d5 | air |  |
| 6 | 65.577 | 0.2 | 1.52972 / 42.7 | element 4, asphere |
| 7 | 49.788 | 1.6 | 1.834 / 37.2 | element 5 |
| 8 | 22.339 | 8.46 | air |  |
| 9 | -108.716 | 1.5 | 1.883 / 40.8 | element 6 |
| 10 | 59.068 | 0.2 | air |  |
| 11 | 35.494 | 7.3 | 1.76182 / 26.5 | element 7 |
| 12 | -24.217 | 1.3 | 1.83481 / 42.7 | element 8 |
| 13 | -84.368 | 1.9 | air |  |
| 14 | -25.933 | 1.3 | 1.6968 / 55.5 | element 9 |
| 15 | -199.735 | d15 | air |  |
| 16 | infinity | 1.4 | air | stop |
| 17 | 61.696 | 3.44 | 1.618 / 63.4 | element 10 |
| 18 | -81.978 | 0.1 | air |  |
| 19 | 35.526 | 3.65 | 1.497 / 81.6 | element 11 |
| 20 | -382.332 | 0.15 | air |  |
| 21 | 32.215 | 4.18 | 1.497 / 81.6 | element 12 |
| 22 | -75.34 | 1.2 | 1.8 / 29.9 | element 13 |
| 23 | 41.357 | d23 | air |  |
| 24 | -119.191 | 1.3 | 1.741 / 52.7 | element 14 |
| 25 | 31.975 | 2.44 | 1.84666 / 23.8 | element 15 |
| 26 | 67.247 | d26 | air |  |
| 27 | 82.546 | 4.14 | 1.61881 / 63.8 | element 16, asphere |
| 28 | -33.323 | 0.1 | air |  |
| 29 | -237.949 | 1.2 | 1.6393 / 44.9 | element 17 |
| 30 | 34.797 | 4.98 | 1.48749 / 70.2 | element 18 |
| 31 | 107.049 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 3.514E-06 | 1.04E-09 | 5.666E-12 | 3.331E-14 |
| 27 | 0 | -1.447E-05 | 8.724E-10 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.15 | mm | 0.0966 | printed | TABLE-US-00017 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 41.9 | mm | 0.168 | printed | TABLE-US-00017 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 31.4 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 99.59 | mm | 0.398 | printed | TABLE-US-00017 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 76 | mm | 0.304 | printed | TABLE-US-00017 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.0 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 340 | mm | 1.36 | printed | TABLE-US-00017 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 97.65 | mm | 0.391 | printed | TABLE-US-00017 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.4 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
