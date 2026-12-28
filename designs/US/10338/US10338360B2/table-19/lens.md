# Zoom lens, 16 elements, 55.555 to 291.199 mm, f/4.12 to 5.85

- lens: US10338360B2/table-19
- source: US10338360B2
- example: Table 19, TABLE-US-00019 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 55.555 to 291.199
- f_number: 4.12 to 5.85
- half_field_deg: 14.8 to 2.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 16 elements
with spherical surfaces only. The focal length is 55.555 to 291.199 mm at f/4.12 to 5.85, with a
half field of 14.8 to 2.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d13 | d19 | d25 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 55.555 | 4.12 | 14.8 | 2.427 | 33.497 | 12.239 | 3.963 | 52.002222 |
| 2 | 100.445 | 4.77 | 8 | 37.118 | 24.699 | 7.965 | 3.418 | 65.619447 |
| 3 | 291.199 | 5.85 | 2.7 | 76.164 | 3.061 | 13.63 | 4.254 | 80.767634 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.019 | 5.94 | 1.51633 / 64.14 | element 1 |
| 2 | 759.176 | 0.2 | air |  |
| 3 | 96.073 | 5.9 | 1.497 / 81.55 | element 2 |
| 4 | 263.439 | 0.834 | air |  |
| 5 | 265.947 | 1.7 | 1.7859 / 44.2 | element 3 |
| 6 | 51.281 | 8.27 | 1.48749 / 70.24 | element 4 |
| 7 | 2486.975 | d7 | air |  |
| 8 | -609.467 | 1.2 | 1.7725 / 49.6 | element 5 |
| 9 | 20.053 | 2.96 | 1.84666 / 23.78 | element 6 |
| 10 | 58.046 | 3 | air |  |
| 11 | -48.533 | 2.9 | 1.80518 / 25.43 | element 7 |
| 12 | -23.544 | 1.1 | 1.9165 / 31.6 | element 8 |
| 13 | -1119.01 | d13 | air |  |
| 14 | 84.036 | 3.22 | 1.72916 / 54.68 | element 9 |
| 15 | -81.719 | 0.2 | air |  |
| 16 | 35.226 | 4.92 | 1.497 / 81.55 | element 10 |
| 17 | -46.205 | 1.2 | 1.8061 / 33.27 | element 11 |
| 18 | 116.068 | 2.7 | air |  |
| 19 | infinity | d19 | air | stop |
| 20 | 57.476 | 1.1 | 1.85026 / 32.27 | element 12 |
| 21 | 29.873 | 1.242 | air |  |
| 22 | 83.008 | 4.54 | 1.58913 / 61.13 | element 13 |
| 23 | -72.432 | 0.2 | air |  |
| 24 | 26.999 | 3.73 | 1.58313 / 59.37 | element 14 |
| 25 | -581.71 | d25 | air |  |
| 26 | -163.715 | 2.11 | 1.78472 / 25.68 | element 15 |
| 27 | -43.02 | 2.028 | air |  |
| 28 | -40.554 | 1 | 1.6968 / 55.53 | element 16 |
| 29 | 28.413 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 55.555 | mm | 0.222 | printed | TABLE-US-00019 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 52 | mm | 0.208 | printed | TABLE-US-00019 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 14.8 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00019 or the text next to it |
| f_2 | focal length | position 2 | 100.445 | mm | 0.402 | printed | TABLE-US-00019 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 65.617 | mm | 0.262 | printed | TABLE-US-00019 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.0 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00019 or the text next to it |
| f_3 | focal length | position 3 | 291.199 | mm | 1.16 | printed | TABLE-US-00019 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 80.754 | mm | 0.323 | printed | TABLE-US-00019 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.7 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
