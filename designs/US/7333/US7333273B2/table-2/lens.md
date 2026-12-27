# Zoom lens, 12 elements, 18.5 to 53.4 mm, f/3.6

- lens: US7333273B2/table-2
- source: US7333273B2
- example: Table 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 53.4
- f_number: 3.6
- half_field_deg: 1.58
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, imaging apparatus and method for
varying focal length". It has 12 elements with spherical surfaces only. The focal length is 18.5 to
53.4 mm at f/3.6, with a half field of 1.58 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d16 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.6 | 1.582 | 31.7472 | 3.0903 | 9.7979 | 38.499611 |
| 2 | 35 | 3.6 | 1.582 | 8.6014 | 7.7851 | 5.1106 | 12.7845 |
| 3 | 53.4 | 3.6 | 1.582 | 1.1 | 11.3819 | 1.5 | 27.2445 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.981 | 1 | 1.51823 / 58.96 | element 1 |
| 2 | 18.9515 | 0.15 | 1.55389 / 38.09 | element 2 |
| 3 | 17.0398 | 8.0792 | air |  |
| 4 | -93.0897 | 1 | 1.51633 / 64.14 | element 3 |
| 5 | 30.6538 | 5.3426 | air |  |
| 6 | 43.2507 | 2.5593 | 1.717362 / 29.51 | element 4 |
| 7 | 133.4367 | d7 | air |  |
| 8 | 92.6644 | 2.5 | 1.51823 / 58.96 | element 5 |
| 9 | -36.667 | 0.1 | air |  |
| 10 | 19.6861 | 3.5 | 1.51823 / 58.96 | element 6 |
| 11 | -37.9326 | 1 | 1.74077 / 27.79 | element 7 |
| 12 | 129.7648 | d12 | air |  |
| 13 | infinity | 1.923 | air | stop |
| 14 | -42.8152 | 3 | 1.80518 / 25.43 | element 8 |
| 15 | -13.8958 | 1 | 1.7725 / 49.61 | element 9 |
| 16 | 40.6606 | d16 | air |  |
| 17 | -101.5211 | 2.4781 | 1.51633 / 64.14 | element 10 |
| 18 | -19.8792 | 0.1 | air |  |
| 19 | 74.2885 | 4.4863 | 1.51633 / 64.14 | element 11 |
| 20 | -15.6848 | 1 | 1.80518 / 25.43 | element 12 |
| 21 | -37.5298 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 53.4 | mm | 0.214 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
