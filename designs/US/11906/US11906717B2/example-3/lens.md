# Zoom lens, 23 elements, 72.801 to 192.001 mm, f/4.66 to 6.05

- lens: US11906717B2/example-3
- source: US11906717B2
- example: Example 3, TABLE-US-00012 in text.md
- type: zoom lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.801 to 192.001
- f_number: 4.66 to 6.05
- half_field_deg: 17.07 to 6.36
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system, and image capture device and interchangeable lens unit including the zoom lens system". It
has 23 elements with spherical surfaces only. The focal length is 72.801 to 192.001 mm at f/4.66 to
6.05, with a half field of 17.07 to 6.36 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d23 | d27 | d31 | d35 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 72.8006 | 4.65781 | 17.0656 | 5.6338 | 37.7638 | 7 | 16.4128 | 21.3965 | 22.632905 |
| 2 | 118.2279 | 5.60005 | 10.3923 | 26.3132 | 21.7946 | 4.2009 | 19.9047 | 17.6841 | 41.596582 |
| 3 | 192.0006 | 6.0543 | 6.3624 | 56.2931 | 13.887 | 2 | 22.3569 | 8.4071 | 58.454133 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 301.9111 | 1.5 | 1.90366 / 31.3 | element 1 |
| 2 | 136.3349 | 0.2 | air |  |
| 3 | 148.3501 | 4.6954 | 1.497 / 81.6 | element 2 |
| 4 | -290.7725 | 0.15 | air |  |
| 5 | 68.8921 | 5.0739 | 1.437 / 95.1 | element 3 |
| 6 | 387.8932 | d6 | air |  |
| 7 | -116.2499 | 1.1 | 1.58913 / 61.3 | element 4 |
| 8 | 79.1638 | 1.201 | air |  |
| 9 | infinity | 1 | 1.59349 / 67 | element 5 |
| 10 | 39.4488 | 0.01 | 1.56732 / 42.8 | element 6 |
| 11 | 39.4488 | 2.5458 | 1.84666 / 23.8 | element 7 |
| 12 | 84.3268 | d12 | air |  |
| 13 | 163.9236 | 2.1133 | 1.87071 / 40.7 | element 8 |
| 14 | -77.2366 | 0.2 | air |  |
| 15 | 30.6513 | 4.2527 | 1.497 / 81.6 | element 9 |
| 16 | -43.9599 | 0.01 | 1.56732 / 42.8 | element 10 |
| 17 | -43.9599 | 1 | 2.001 / 29.1 | element 11 |
| 18 | 122.1924 | 2 | air |  |
| 19 | infinity | 4.4871 | air | stop |
| 20 | 772.6217 | 0.8 | 1.85344 / 26.5 | element 12 |
| 21 | 42.6049 | 0.01 | 1.56732 / 42.8 | element 13 |
| 22 | 42.6049 | 2.845 | 1.8061 / 33.3 | element 14 |
| 23 | -58.6641 | d23 | air |  |
| 24 | 5192.8451 | 2.5966 | 1.86966 / 20 | element 15 |
| 25 | -25.8143 | 0.01 | 1.56732 / 42.8 | element 16 |
| 26 | -25.8143 | 0.6 | 1.8061 / 33.3 | element 17 |
| 27 | 27.8801 | d27 | air |  |
| 28 | 60.9574 | 6.2597 | 1.65763 / 55.4 | element 18 |
| 29 | -33.4766 | 0.01 | 1.56732 / 42.8 | element 19 |
| 30 | -33.4766 | 1.2 | 1.881 / 20.9 | element 20 |
| 31 | -51.12 | d31 | air |  |
| 32 | -86.9612 | 3.653 | 1.85883 / 30 | element 21 |
| 33 | -32.9299 | 0.01 | 1.56732 / 42.8 | element 22 |
| 34 | -32.9299 | 1.3 | 1.8042 / 46.5 | element 23 |
| 35 | 99.1101 | d35 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.8006 | mm | 0.291 | printed | TABLE-US-00012 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 22.63496 | mm | 0.0905 | printed | TABLE-US-00012 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 17.0656 deg, position 1 | 21.633 | mm | 0.433 | printed | TABLE-US-00012 or the text next to it |
| f_2 | focal length | position 2 | 118.2279 | mm | 0.473 | printed | TABLE-US-00012 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 41.59907 | mm | 0.166 | printed | TABLE-US-00012 or the text next to it |
| f_3 | focal length | position 3 | 192.0006 | mm | 0.768 | printed | TABLE-US-00012 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 58.45678 | mm | 0.234 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
