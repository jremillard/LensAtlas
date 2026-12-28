# Zoom lens, 17 elements, 69.99 to 299.93 mm, f/4.31 to 5.77

- lens: US7158315B2/table-9
- source: US7158315B2
- example: Table 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 69.99 to 299.93
- f_number: 4.31 to 5.77
- half_field_deg: 17.2 to 4.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 17 elements with
spherical surfaces only. The focal length is 69.99 to 299.93 mm at f/4.31 to 5.77, with a half field
of 17.2 to 4.03 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d19 | d27 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 69.99 | 4.31 | 17.195 | 7.77097 | 25.75941 | 3.9428 | 10.15139 | 50.269537 |
| 2 | 134.96 | 5.28 | 8.97 | 31.32565 | 15.14446 | 7.03157 | 2.54225 | 74.119067 |
| 3 | 299.93 | 5.77 | 4.03 | 57.66235 | 0.5 | 7.76808 | 0.5 | 85.256962 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.7828 | 1.5 | 1.80518 / 25.43 | element 1 |
| 2 | 74.2801 | 7.7806 | 1.497 / 81.61 | element 2 |
| 3 | -314.2885 | 0.5 | air |  |
| 4 | 84.1721 | 4.0034 | 1.497 / 81.61 | element 3 |
| 5 | 192.0413 | d5 | air |  |
| 6 | -289.0462 | 1.5 | 1.7725 / 49.61 | element 4 |
| 7 | 37.2942 | 5.1639 | air |  |
| 8 | -36.2718 | 1.5 | 1.713 / 53.85 | element 5 |
| 9 | 42.307 | 3.9288 | 1.84666 / 23.78 | element 6 |
| 10 | -275.68 | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | infinity | 2.5521 | 1.7725 / 49.61 | element 7 |
| 13 | -91.7378 | 0.5 | air |  |
| 14 | 44.2611 | 6.7347 | 1.497 / 81.61 | element 8 |
| 15 | -34.2879 | 0.6605 | air |  |
| 16 | -32.1236 | 1.5 | 1.834 / 37.17 | element 9 |
| 17 | -239.8905 | 0.5 | air |  |
| 18 | 48.9662 | 4.7058 | 1.497 / 81.61 | element 10 |
| 19 | -95.8226 | d19 | air |  |
| 20 | 38.722 | 5.1115 | 1.497 / 81.61 | element 11 |
| 21 | -81.1156 | 3.8 | air |  |
| 22 | -1244.0407 | 1.5 | 1.816 / 46.63 | element 12 |
| 23 | 18.1395 | 0.5544 | air |  |
| 24 | 18.4154 | 3.9902 | 1.6398 / 34.47 | element 13 |
| 25 | 57.0111 | 3.8499 | air |  |
| 26 | -24.5068 | 1.5 | 1.7432 / 49.32 | element 14 |
| 27 | -42.234 | d27 | air |  |
| 28 | 106.2163 | 1.5 | 1.84666 / 23.78 | element 15 |
| 29 | 36.1752 | 3.2036 | air |  |
| 30 | 51.9898 | 4.5496 | 1.6668 / 33.04 | element 16 |
| 31 | -45.3816 | 3.9985 | air |  |
| 32 | -24.1064 | 1.5 | 1.816 / 46.63 | element 17 |
| 33 | -36.1573 | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 69.99 | mm | 0.28 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 134.96 | mm | 0.54 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 299.93 | mm | 1.2 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: Abbe numbers.
