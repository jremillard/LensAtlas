# Zoom lens, 16 elements, 55.443 to 291.003 mm, f/4.2 to 6.42

- lens: US10338360B2/table-31
- source: US10338360B2
- example: Table 31, TABLE-US-00031 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 55.443 to 291.003
- f_number: 4.2 to 6.42
- half_field_deg: 14.9 to 2.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 16 elements
with spherical surfaces only. The focal length is 55.443 to 291.003 mm at f/4.2 to 6.42, with a half
field of 14.9 to 2.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d19 | d24 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 55.443 | 4.2 | 14.9 | 2.717 | 35.162 | 6.82 | 20.558 | 8.04 | 39.137827 |
| 2 | 101.06 | 4.61 | 8 | 47.731 | 22.807 | 7.034 | 13.178 | 8.552 | 46.008682 |
| 3 | 291.003 | 6.42 | 2.7 | 88.629 | 3.255 | 24.997 | 3.973 | 3.3 | 60.481455 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.81 | 4.968 | 1.618 / 63.33 | element 1 |
| 2 | 374.923 | 0.506 | air |  |
| 3 | 89.49 | 1.7 | 1.79952 / 42.22 | element 2 |
| 4 | 39.229 | 8.27 | 1.48749 / 70.24 | element 3 |
| 5 | 129.716 | d5 | air |  |
| 6 | -108.797 | 1.2 | 1.804 / 46.58 | element 4 |
| 7 | 36.38 | 3.142 | 1.84666 / 23.78 | element 5 |
| 8 | 418.017 | 2.208 | air |  |
| 9 | -52.941 | 1.1 | 1.79952 / 42.22 | element 6 |
| 10 | 66.015 | 2.48 | 1.84666 / 23.78 | element 7 |
| 11 | 181.695 | d11 | air |  |
| 12 | 67.996 | 3.859 | 1.603 / 65.44 | element 8 |
| 13 | -138.171 | 0.214 | air |  |
| 14 | 62.542 | 1.2 | 1.90366 / 31.31 | element 9 |
| 15 | 32.964 | 4.96 | 1.53775 / 74.7 | element 10 |
| 16 | -63.402 | 2.7 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | -33.581 | 1.1 | 1.804 / 46.58 | element 11 |
| 19 | -66.971 | d19 | air |  |
| 20 | 185.732 | 3.54 | 1.7432 / 49.34 | element 12 |
| 21 | -45.898 | 0.2 | air |  |
| 22 | 38.513 | 5.272 | 1.497 / 81.55 | element 13 |
| 23 | -45.292 | 1.2 | 1.9165 / 31.6 | element 14 |
| 24 | -471.849 | d24 | air |  |
| 25 | -99.089 | 2.11 | 1.84666 / 23.78 | element 15 |
| 26 | -32.089 | 1 | 1.72916 / 54.68 | element 16 |
| 27 | 31.171 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 55.443 | mm | 0.222 | printed | TABLE-US-00031 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.132 | mm | 0.157 | printed | TABLE-US-00031 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 14.9 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00031 or the text next to it |
| f_2 | focal length | position 2 | 101.06 | mm | 0.404 | printed | TABLE-US-00031 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 46 | mm | 0.184 | printed | TABLE-US-00031 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.0 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00031 or the text next to it |
| f_3 | focal length | position 3 | 291.003 | mm | 1.16 | printed | TABLE-US-00031 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 60.457 | mm | 0.242 | printed | TABLE-US-00031 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.7 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00031 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
