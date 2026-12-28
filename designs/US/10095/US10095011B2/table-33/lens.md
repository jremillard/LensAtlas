# Zoom lens, 18 elements, 16.48 to 48.5 mm, f/2.9

- lens: US10095011B2/table-33
- source: US10095011B2
- example: Table 33, TABLE-US-00033 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 48.5
- f_number: 2.9
- half_field_deg: 42 to 16.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 18 elements
and 3 aspheric surfaces. The focal length is 16.48 to 48.5 mm at f/2.9, with a half field of 42 to
16.3 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d15 | d22 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 2.9 | 42 | 2.794 | 20.451 | 7.37 | 37.498987 |
| 2 | 28.36 | 2.9 | 26.8 | 15.364 | 8.497 | 3.126 | 51.002554 |
| 3 | 48.5 | 2.9 | 16.3 | 28.111 | 1.1 | 1 | 68.1097 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 455.149 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | 131.963 | 4.942 | 1.7725 / 49.6 | element 2 |
| 3 | 546.122 | 0.15 | air |  |
| 4 | 52.585 | 5.486 | 1.755 / 52.3 | element 3 |
| 5 | 136.227 | d5 | air |  |
| 6 | 81.763 | 0.3 | 1.52972 / 42.7 | element 4, asphere |
| 7 | 53.214 | 1.2 | 1.883 / 40.8 | element 5 |
| 8 | 14.964 | 9.652 | air |  |
| 9 | -37.59 | 1 | 1.883 / 40.8 | element 6 |
| 10 | 57.045 | 0.426 | air |  |
| 11 | 40.427 | 5.097 | 1.65412 / 39.7 | element 7 |
| 12 | -29.345 | 1.727 | air |  |
| 13 | -18.881 | 1 | 1.72916 / 54.7 | element 8 |
| 14 | 101.578 | 3.36 | 1.84666 / 23.8 | element 9 |
| 15 | -45.58 | d15 | air |  |
| 16 | infinity | 1.5 | air | stop |
| 17 | 50.631 | 4.684 | 1.7725 / 49.5 | element 10 |
| 18 | -76.96 | 0.2 | air | asphere |
| 19 | 35.316 | 4.546 | 1.43875 / 95 | element 11 |
| 20 | -152.635 | 3.818 | air |  |
| 21 | -34.238 | 1.2 | 1.83481 / 42.7 | element 12 |
| 22 | 81.143 | d22 | air |  |
| 23 | 35.069 | 6.684 | 1.497 / 81.6 | element 13 |
| 24 | -41.334 | 1 | air |  |
| 25 | 527.008 | 2.2 | 1.84666 / 23.8 | element 14 |
| 26 | 74.427 | 0.5 | 1.52972 / 42.7 | element 15 |
| 27 | 565.323 | 2.115 | air | asphere |
| 28 | -65.06 | 1 | 1.90366 / 31.3 | element 16 |
| 29 | 75.191 | 5.88 | 1.497 / 81.6 | element 17 |
| 30 | -35.471 | 1 | air |  |
| 31 | -273.505 | 5.371 | 1.72 / 43.7 | element 18 |
| 32 | -40.134 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 2.081E-05 | -4.656E-08 | 2.295E-10 | -6.611E-13 | 1.09E-15 |
| 18 | 0 | -1.87E-06 | -2.03E-09 | -6.319E-12 | 3.177E-14 | 0 |
| 27 | 0 | 2.638E-05 | 7.548E-09 | 2.182E-11 | -1.747E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | TABLE-US-00033 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.5 | mm | 0.15 | printed | TABLE-US-00033 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.0 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00033 or the text next to it |
| f_2 | focal length | position 2 | 28.36 | mm | 0.113 | printed | TABLE-US-00033 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 51 | mm | 0.204 | printed | TABLE-US-00033 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 26.8 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00033 or the text next to it |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | TABLE-US-00033 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 68.11 | mm | 0.272 | printed | TABLE-US-00033 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 16.3 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00033 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
