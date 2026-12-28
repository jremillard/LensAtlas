# Zoom lens, 17 elements, 72.1 to 194 mm, f/4.14 to 4.17

- lens: US11175484B2/example-4
- source: US11175484B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.1 to 194
- f_number: 4.14 to 4.17
- half_field_deg: 16.65 to 6.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by NIKON CORPORATION from the patent "Variable magnification optical system comprising
four lens groups of +−+− or five lens groups of +−+−+ refractive powers, optical equipment, imaging
equipment and method for manufacturing variable magnification optical system". It has 17 elements
with spherical surfaces only. The focal length is 72.1 to 194 mm at f/4.14 to 4.17, with a half
field of 16.65 to 6.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d26 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 72.1 | 4.14 | 16.65 | 2 | 52.654 | 3 | 77.519239 |
| 2 | 99.7 | 4.17 | 11.92 | 20.205 | 34.449 | 5.81 | 74.708391 |
| 3 | 194 | 4.17 | 6.1 | 52.654 | 2 | 5.41 | 75.110165 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 122.9116 | 5.364 | 1.48749 / 70.31 | element 1 |
| 2 | 642.7135 | 0.2 | air |  |
| 3 | 93.736 | 1.7 | 1.8061 / 33.34 | element 2 |
| 4 | 60.6328 | 10.593 | 1.497 / 81.73 | element 3 |
| 5 | 4543.6426 | d5 | air |  |
| 6 | 289.414 | 1 | 1.7725 / 49.62 | element 4 |
| 7 | 37.2424 | 9.821 | air |  |
| 8 | 38.9626 | 3.72 | 1.84666 / 23.8 | element 5 |
| 9 | 91.2165 | 1 | 1.804 / 46.6 | element 6 |
| 10 | 52.4749 | 3.56 | air |  |
| 11 | -100.3987 | 1 | 1.60311 / 60.69 | element 7 |
| 12 | 253.6299 | d12 | air |  |
| 13 | 44.5612 | 5.223 | 1.66446 / 35.87 | element 8 |
| 14 | -90.1338 | 0.2 | air |  |
| 15 | 59.0915 | 5.257 | 1.497 / 81.73 | element 9 |
| 16 | -42.3802 | 1 | 1.902 / 25.26 | element 10 |
| 17 | 593.6378 | 1.136 | air |  |
| 18 | infinity | 6.982 | air | stop |
| 19 | -54.8344 | 3.877 | 1.80518 / 25.45 | element 11 |
| 20 | -21.3112 | 1.42 | 1.66755 / 41.87 | element 12 |
| 21 | 63.0651 | 4.382 | air |  |
| 22 | -154.1165 | 1 | 1.90366 / 31.27 | element 13 |
| 23 | 34.7644 | 5.687 | 1.603 / 65.44 | element 14 |
| 24 | -40.7282 | 0.2 | air |  |
| 25 | 46.6093 | 4.036 | 1.804 / 46.6 | element 15 |
| 26 | -182.7333 | d26 | air |  |
| 27 | 191.1371 | 2.7 | 1.84666 / 23.8 | element 16 |
| 28 | -192.1184 | 1.091 | air |  |
| 29 | -151.1748 | 1 | 1.61772 / 49.81 | element 17 |
| 30 | 34.1179 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.1 | mm | 0.288 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 77.52 | mm | 0.31 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.65 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 99.7 | mm | 0.399 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 74.71 | mm | 0.299 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.92 deg, position 2 | 21.6 | mm | 0.432 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 194 | mm | 0.776 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 75.11 | mm | 0.3 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.1 deg, position 3 | 21.6 | mm | 0.432 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
