# Zoom lens, 19 elements, 17.5 to 67.89 mm, f/3.5 to 5.5

- lens: US9798123B2/table-21
- source: US9798123B2
- example: Table 21, TABLE-US-00021 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.5 to 67.89
- f_number: 3.5 to 5.5
- half_field_deg: 40.4 to 11.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 19 elements
and 2 aspheric surfaces. The focal length is 17.5 to 67.89 mm at f/3.5 to 5.5, with a half field of
40.4 to 11.6 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d17 | d23 | d26 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 17.5 | 3.5 | 40.4 | 2.482 | 14.2 | 3.5 | 19.749 | 38.032034 |
| 2 | 35.17 | 4.5 | 21.8 | 17.752 | 5.548 | 11.977 | 7.381 | 51.124872 |
| 3 | 67.89 | 5.5 | 11.6 | 35.452 | 1.512 | 17.59 | 1.5 | 64.535831 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 312.054 | 1.7 | 1.84666 / 23.8 | element 1 |
| 2 | 83.15 | 6.08 | 1.72916 / 54.7 | element 2 |
| 3 | 3713.464 | 0.1 | air |  |
| 4 | 51.484 | 5.5 | 1.816 / 46.6 | element 3 |
| 5 | 111.252 | d5 | air |  |
| 6 | 57.987 | 0.38 | 1.52972 / 42.7 | element 4, asphere |
| 7 | 57.987 | 1.2 | 1.741 / 52.7 | element 5 |
| 8 | 13.301 | 5.8 | air |  |
| 9 | -182.193 | 1.1 | 1.83481 / 42.7 | element 6 |
| 10 | 42.265 | 1.41 | air |  |
| 11 | -131.27 | 0.85 | 1.83481 / 42.7 | element 7 |
| 12 | 39.619 | 0.1 | air |  |
| 13 | 27.317 | 4.79 | 1.6727 / 32.1 | element 8 |
| 14 | -45.189 | 1.73 | air |  |
| 15 | -19.605 | 1 | 1.804 / 46.6 | element 9 |
| 16 | 157.471 | 2.47 | 1.84666 / 23.8 | element 10 |
| 17 | -42.405 | d17 | air |  |
| 18 | infinity | 1 | air | stop |
| 19 | 117.956 | 2.77 | 1.59522 / 67.7 | element 11 |
| 20 | -32.503 | 0.1 | air |  |
| 21 | 37.333 | 3.45 | 1.497 / 81.6 | element 12 |
| 22 | -21.787 | 1 | 1.85026 / 32.3 | element 13 |
| 23 | -45.751 | d23 | air |  |
| 24 | -40.509 | 2.47 | 1.85026 / 32.3 | element 14 |
| 25 | -19.088 | 1 | 1.72916 / 54.7 | element 15 |
| 26 | 231.691 | d26 | air |  |
| 27 | 35.536 | 6 | 1.53775 / 74.7 | element 16 |
| 28 | -35.784 | 0.1 | air |  |
| 29 | 728.467 | 0.15 | 1.52972 / 42.7 | element 17, asphere |
| 30 | 728.467 | 1.5 | 1.85026 / 32.3 | element 18 |
| 31 | 26.26 | 5.17 | 1.48749 / 70.2 | element 19 |
| 32 | -67.178 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | 9.587E-06 | -2.197E-08 | 5.434E-11 |
| 29 | 0 | -1.816E-05 | -1.419E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.5 | mm | 0.07 | printed | TABLE-US-00021 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.03 | mm | 0.152 | printed | TABLE-US-00021 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.4 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00021 or the text next to it |
| f_2 | focal length | position 2 | 35.17 | mm | 0.141 | printed | TABLE-US-00021 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 51.13 | mm | 0.205 | printed | TABLE-US-00021 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.8 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00021 or the text next to it |
| f_3 | focal length | position 3 | 67.89 | mm | 0.272 | printed | TABLE-US-00021 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 64.54 | mm | 0.258 | printed | TABLE-US-00021 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.6 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
