# Zoom lens, 16 elements, 72.1 to 292 mm, f/4.57 to 5.88

- lens: US10761304B2/example-5
- source: US10761304B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.1 to 292
- f_number: 4.57 to 5.88
- half_field_deg: 16.82 to 4.13
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by NIKON CORPORATION from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 16 elements with spherical surfaces only. The
focal length is 72.1 to 292 mm at f/4.57 to 5.88, with a half field of 16.82 to 4.13 degrees. The
table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d22 | d26 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 72.1 | 4.57 | 16.82 | 2 | 42.573 | 24.947 | 2 | 17.243 | 38.316362 |
| 2 | 100 | 4.79 | 11.98 | 25.563 | 33.49 | 23.743 | 3.203 | 17.537 | 41.662089 |
| 3 | 292 | 5.88 | 4.13 | 73.573 | 2 | 24.947 | 2 | 19.544 | 60.015877 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 410.0484 | 3.688 | 1.48749 / 70.31 | element 1 |
| 2 | -563.1103 | 0.2 | air |  |
| 3 | 102.5753 | 1.7 | 1.6727 / 32.19 | element 2 |
| 4 | 66.0707 | 7.494 | 1.497 / 81.73 | element 3 |
| 5 | 15350.026 | d5 | air |  |
| 6 | 139.4435 | 1 | 1.8061 / 40.97 | element 4 |
| 7 | 35.1229 | 7.231 | air |  |
| 8 | 37.6103 | 2.601 | 1.84666 / 23.8 | element 5 |
| 9 | 56.2791 | 4.573 | air |  |
| 10 | -62.1771 | 1 | 1.7 / 48.11 | element 6 |
| 11 | 45.7876 | 3.019 | 1.84666 / 23.8 | element 7 |
| 12 | 152.3777 | d12 | air |  |
| 13 | 118.3464 | 3.864 | 1.79952 / 42.09 | element 8 |
| 14 | -66.5127 | 0.2 | air |  |
| 15 | 41.1734 | 5.431 | 1.497 / 81.73 | element 9 |
| 16 | -51.3614 | 1 | 1.85026 / 32.35 | element 10 |
| 17 | 129.2055 | 1.61 | air |  |
| 18 | infinity | d18 | air | stop |
| 19 | 79.6726 | 4.263 | 1.5168 / 63.88 | element 11 |
| 20 | -41.5025 | 1.192 | air |  |
| 21 | -36.1506 | 1 | 1.801 / 34.92 | element 12 |
| 22 | -57.7482 | d22 | air |  |
| 23 | 360.1366 | 1 | 1.90366 / 31.27 | element 13 |
| 24 | 48.3936 | 6.817 | air |  |
| 25 | -37.2103 | 2.515 | 1.80518 / 25.45 | element 14 |
| 26 | -27.2408 | d26 | air |  |
| 27 | -22.171 | 1 | 1.804 / 46.6 | element 15 |
| 28 | -62.344 | 0.2 | air |  |
| 29 | 129.8338 | 3.64 | 1.71736 / 29.57 | element 16 |
| 30 | -94.8486 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.1 | mm | 0.288 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.32 | mm | 0.153 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.82 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 41.66 | mm | 0.167 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.98 deg, position 2 | 21.6 | mm | 0.432 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 292 | mm | 1.17 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 60.02 | mm | 0.24 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.13 deg, position 3 | 21.6 | mm | 0.432 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
