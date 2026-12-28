# Zoom lens, 13 elements, 40.88 to 146.91 mm, f/4.08 to 5.71

- lens: US8331035B2/example-3
- source: US8331035B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 40.88 to 146.91
- f_number: 4.08 to 5.71
- half_field_deg: 15.65 to 4.28
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image pickup apparatus". It has 13 elements with
spherical surfaces only. The focal length is 40.88 to 146.91 mm at f/4.08 to 5.71, with a half field
of 15.65 to 4.28 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d22 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 40.88 | 4.08 | 15.655 | 1.17 | 17.62 | 9.49 | 16.81 |
| 2 | 77.42 | 4.39 | 8.095 | 35.49 | 5.12 | 10.87 | 19.99 |
| 3 | 146.91 | 5.71 | 4.28 | 56.69 | 1 | 1.23 | 44.75 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.021 | 5.1 | 1.48749 / 70.23 | element 1 |
| 2 | -95.003 | 1.02 | air |  |
| 3 | -92.454 | 2.1 | 1.80518 / 25.42 | element 2 |
| 4 | -182.076 | d4 | air |  |
| 5 | 2229.024 | 1 | 1.72916 / 54.68 | element 3 |
| 6 | 19.773 | 1.26 | air |  |
| 7 | 20.95 | 2.01 | 1.84666 / 23.78 | element 4 |
| 8 | 38.779 | 1.95 | air |  |
| 9 | -32.76 | 1 | 1.713 / 53.87 | element 5 |
| 10 | -88.704 | d10 | air |  |
| 11 | infinity | 1.7 | air | stop |
| 12 | 56.044 | 2.28 | 1.51633 / 64.14 | element 6 |
| 13 | -64.509 | 0.14 | air |  |
| 14 | 21.499 | 4.22 | 1.48749 / 70.23 | element 7 |
| 15 | -40.786 | 1 | 1.90366 / 31.32 | element 8 |
| 16 | -148.154 | 9.23 | air |  |
| 17 | -43.203 | 1.8 | 1.834 / 37.16 | element 9 |
| 18 | 26.121 | 2.72 | air |  |
| 19 | 93.813 | 2.7 | 1.51633 / 64.14 | element 10 |
| 20 | -26.277 | 0.14 | air |  |
| 21 | 29.694 | 2.65 | 1.60311 / 60.64 | element 11 |
| 22 | -78.103 | d22 | air |  |
| 23 | -35.969 | 0.9 | 1.634 / 22.88 | element 12 |
| 24 | -22.585 | 4.38 | air |  |
| 25 | -19.718 | 1 | 1.57099 / 50.8 | element 13 |
| 26 | 87.496 | d26 | air |  |
| 27 | infinity | 4.7 | 1.51633 / 64.14 |  |
| 28 | infinity | 1.6 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40.88 | mm | 0.164 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 77.42 | mm | 0.31 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 146.91 | mm | 0.588 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
