# Zoom lens, 20 elements, 7.99 to 138.3 mm, f/1.85 to 2.76

- lens: US8824062B2/example-5
- source: US8824062B2
- example: Example 5, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.99 to 138.3
- f_number: 1.85 to 2.76
- half_field_deg: 36.65 to 2.26
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 20
elements with spherical surfaces only. The focal length is 7.99 to 138.3 mm at f/1.85 to 2.76, with
a half field of 36.65 to 2.26 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d17 | d20 |
|---|---|---|---|---|---|---|
| 1 | 7.99 | 1.85 | 36.645 | 0.76 | 50.08 | 4.59 |
| 2 | 33.23 | 1.85 | 9.165 | 34.24 | 11.83 | 9.56 |
| 3 | 138.3 | 2.76 | 2.26 | 48.26 | 5.89 | 1.29 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 897.6297 | 1.85 | 1.805181 / 25.4 | element 1 |
| 2 | 92.0187 | 23.595 | air |  |
| 3 | 101.8243 | 15.732 | 1.433871 / 95.2 | element 2 |
| 4 | -117.4187 | 0.12 | air |  |
| 5 | 41.0704 | 10.197 | 1.569075 / 71.3 | element 3 |
| 6 | 322.21 | d6 | air |  |
| 7 | 49.6509 | 0.8 | 2.0033 / 28.3 | element 4 |
| 8 | 12.9667 | 4.898 | air |  |
| 9 | -59.7435 | 0.8 | 1.882997 / 40.8 | element 5 |
| 10 | 34.5968 | 0.12 | air |  |
| 11 | 25.149 | 5.934 | 1.808095 / 22.8 | element 6 |
| 12 | -18.9122 | 0.8 | 1.834807 / 42.7 | element 7 |
| 13 | 94.7311 | 0.12 | air |  |
| 14 | 32.0059 | 4.514 | 1.669979 / 39.3 | element 8 |
| 15 | -24.7806 | 0.12 | air |  |
| 16 | -24.394 | 0.8 | 1.882997 / 40.8 | element 9 |
| 17 | 177.0993 | d17 | air |  |
| 18 | -26.1475 | 3.295 | 1.846609 / 23.8 | element 10 |
| 19 | -15.7555 | 0.8 | 1.816 / 46.6 | element 11 |
| 20 | -156.4289 | d20 | air |  |
| 21 | infinity | 1.6 | air | stop |
| 22 | 717373.8675 | 4.2 | 1.816 / 46.6 | element 12 |
| 23 | -36.3545 | 0.12 | air |  |
| 24 | 54.9634 | 7.344 | 1.51633 / 64.1 | element 13 |
| 25 | -29.3178 | 1.2 | 1.882997 / 40.8 | element 14 |
| 26 | -114.1687 | 30.139 | air |  |
| 27 | -59.6741 | 3.361 | 1.517417 / 52.4 | element 15 |
| 28 | -31.9622 | 0.5 | air |  |
| 29 | 30.8945 | 5.925 | 1.48749 / 70.2 | element 16 |
| 30 | 1374.8591 | 1.2 | 1.8061 / 33.3 | element 17 |
| 31 | 21.4373 | 1.095 | air |  |
| 32 | 22.4383 | 8.561 | 1.496999 / 81.5 | element 18 |
| 33 | -24.3572 | 1.2 | 1.882997 / 40.8 | element 19 |
| 34 | -133.1291 | 0.12 | air |  |
| 35 | 62.3256 | 8.89 | 1.595509 / 39.2 | element 20 |
| 36 | -56.5991 | 0 | air |  |
| 37 | infinity | 33 | 1.608589 / 46.4 |  |
| 38 | infinity | 13.2 | 1.516329 / 64.1 |  |
| 39 | infinity | 10.417 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.99 | mm | 0.032 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 33.23 | mm | 0.133 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 138.3 | mm | 0.553 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
