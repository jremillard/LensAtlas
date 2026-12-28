# Zoom lens, 23 elements, 72.8 to 287.997 mm, f/4.55 to 5.85

- lens: US11906717B2/example-1
- source: US11906717B2
- example: Example 1, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.8 to 287.997
- f_number: 4.55 to 5.85
- half_field_deg: 16.65 to 4.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system, and image capture device and interchangeable lens unit including the zoom lens system". It
has 23 elements with spherical surfaces only. The focal length is 72.8 to 287.997 mm at f/4.55 to
5.85, with a half field of 16.65 to 4.25 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d19 | d23 | d27 | d31 | d35 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 72.8 | 4.54605 | 16.6501 | 3.2665 | 35.1758 | 9.687 | 4.2909 | 11.3199 | 28.6871 | 22.631179 |
| 2 | 144.7974 | 5.43172 | 8.3925 | 33.0367 | 19.5944 | 5.5015 | 7.8833 | 19.9125 | 15.0691 | 43.829317 |
| 3 | 287.997 | 5.85441 | 4.2458 | 62.7665 | 4 | 4.773 | 3.9453 | 36.7084 | 1 | 61.261432 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 149.0293 | 1.7 | 1.90366 / 31.3 | element 1 |
| 2 | 90.2201 | 0.2 | air |  |
| 3 | 94.6947 | 5.47 | 1.497 / 81.6 | element 2 |
| 4 | -1397.9052 | 0.15 | air |  |
| 5 | 71.4589 | 5.86 | 1.437 / 95.1 | element 3 |
| 6 | 960.248 | d6 | air |  |
| 7 | -150.7398 | 1.1 | 1.58913 / 61.3 | element 4 |
| 8 | 61.4845 | 1.5325 | air |  |
| 9 | 4030.4763 | 1 | 1.59349 / 67 | element 5 |
| 10 | 30.7258 | 0.01 | 1.56732 / 42.8 | element 6 |
| 11 | 30.7258 | 2.94 | 1.84666 / 23.8 | element 7 |
| 12 | 59.5523 | d12 | air |  |
| 13 | 219.4495 | 2.62 | 1.87071 / 40.7 | element 8 |
| 14 | -69.3302 | 0.2 | air |  |
| 15 | 36.1872 | 5.29 | 1.497 / 81.6 | element 9 |
| 16 | -38.6611 | 0.01 | 1.56732 / 42.8 | element 10 |
| 17 | -38.6611 | 1 | 2.001 / 29.1 | element 11 |
| 18 | 262.0546 | 3 | air |  |
| 19 | infinity | d19 | air | stop |
| 20 | -127.3572 | 0.8 | 1.84666 / 23.8 | element 12 |
| 21 | 226.5087 | 0.01 | 1.56732 / 42.8 | element 13 |
| 22 | 226.5087 | 2.79 | 1.8061 / 33.3 | element 14 |
| 23 | -44.7184 | d23 | air |  |
| 24 | 342.1455 | 2.45 | 1.86966 / 20 | element 15 |
| 25 | -38.6393 | 0.01 | 1.56732 / 42.8 | element 16 |
| 26 | -38.6393 | 0.6 | 1.8061 / 33.3 | element 17 |
| 27 | 32.1349 | d27 | air |  |
| 28 | 67.746 | 5.64 | 1.65844 / 50.9 | element 18 |
| 29 | -34.5895 | 0.01 | 1.56732 / 42.8 | element 19 |
| 30 | -34.5895 | 1.2 | 1.92286 / 20.9 | element 20 |
| 31 | -51.3411 | d31 | air |  |
| 32 | -69.6444 | 3.87 | 1.85883 / 30 | element 21 |
| 33 | -28.1286 | 0.01 | 1.56732 / 42.8 | element 22 |
| 34 | -28.1286 | 1.3 | 1.8042 / 46.5 | element 23 |
| 35 | 110.5423 | d35 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.8 | mm | 0.291 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 22.63464 | mm | 0.0905 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.6501 deg, position 1 | 21.633 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 144.7974 | mm | 0.579 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 43.83449 | mm | 0.175 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.3925 deg, position 2 | 21.633 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 287.997 | mm | 1.15 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 61.26739 | mm | 0.245 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.2458 deg, position 3 | 21.633 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
