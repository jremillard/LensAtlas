# Zoom lens, 14 elements, 56.5 to 291.183 mm, f/4.6 to 6.58

- lens: US10338360B2/table-22
- source: US10338360B2
- example: Table 22, TABLE-US-00022 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 56.5 to 291.183
- f_number: 4.6 to 6.58
- half_field_deg: 14.5 to 2.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 14 elements
with spherical surfaces only. The focal length is 56.5 to 291.183 mm at f/4.6 to 6.58, with a half
field of 14.5 to 2.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 56.5 | 4.6 | 14.5 | 6.36 | 35.327 | 15.053 | 3.182 | 51.995873 |
| 2 | 121.921 | 5.58 | 6.6 | 45.954 | 20.675 | 13.327 | 3.572 | 67.98569 |
| 3 | 291.183 | 6.58 | 2.7 | 77.877 | 3 | 17.0505 | 3.3 | 82.221241 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.185 | 5.94 | 1.51633 / 64.14 | element 1 |
| 2 | 1830.88 | 0.15 | air |  |
| 3 | 115.982 | 1.7 | 1.7859 / 44.2 | element 2 |
| 4 | 40.698 | 8.27 | 1.48749 / 70.24 | element 3 |
| 5 | 518.618 | d5 | air |  |
| 6 | -258.147 | 1.2 | 1.79952 / 42.2 | element 4 |
| 7 | 18.696 | 2.96 | 1.84666 / 23.78 | element 5 |
| 8 | 66.301 | 2.101 | air |  |
| 9 | -43.026 | 1.1 | 1.804 / 46.58 | element 6 |
| 10 | -1304.849 | d10 | air |  |
| 11 | 84.443 | 3.22 | 1.72916 / 54.68 | element 7 |
| 12 | -105.929 | 0.2 | air |  |
| 13 | 29.495 | 4.92 | 1.497 / 81.55 | element 8 |
| 14 | -62.708 | 1.2 | 1.8061 / 33.27 | element 9 |
| 15 | 95.293 | 2.7 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 94.317 | 1.1 | 1.8061 / 33.27 | element 10 |
| 18 | 28.435 | 1.242 | air |  |
| 19 | 59.789 | 4.54 | 1.58913 / 61.13 | element 11 |
| 20 | -57.035 | 0.2 | air |  |
| 21 | 23.908 | 3.73 | 1.58313 / 59.37 | element 12 |
| 22 | 146.952 | d22 | air |  |
| 23 | -174.932 | 2.11 | 1.78472 / 25.68 | element 13 |
| 24 | -43.449 | 1.978 | air |  |
| 25 | -39.978 | 1 | 1.6968 / 55.53 | element 14 |
| 26 | 32.076 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.5 | mm | 0.226 | printed | TABLE-US-00022 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 52 | mm | 0.208 | printed | TABLE-US-00022 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 14.5 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00022 or the text next to it |
| f_2 | focal length | position 2 | 121.921 | mm | 0.488 | printed | TABLE-US-00022 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 67.988 | mm | 0.272 | printed | TABLE-US-00022 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.6 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00022 or the text next to it |
| f_3 | focal length | position 3 | 291.183 | mm | 1.16 | printed | TABLE-US-00022 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 82.212 | mm | 0.329 | printed | TABLE-US-00022 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.7 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
