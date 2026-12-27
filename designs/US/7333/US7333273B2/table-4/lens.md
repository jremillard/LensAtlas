# Zoom lens, 12 elements, 18.5 to 53.4 mm, f/3.6

- lens: US7333273B2/table-4
- source: US7333273B2
- example: Table 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 53.4
- f_number: 3.6
- half_field_deg: 1.61
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, imaging apparatus and method for
varying focal length". It has 12 elements with spherical surfaces only. The focal length is 18.5 to
53.4 mm at f/3.6, with a half field of 1.61 degrees. The table gives 3 positions.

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
| 1 | 18.5 | 3.6 | 1.614 | 32.3039 | 1.9177 | 9.463 | 38.499316 |
| 2 | 35 | 3.6 | 1.614 | 8.9287 | 6.5244 | 4.8668 | 12.825 |
| 3 | 53.4 | 3.6 | 1.614 | 1.1 | 9.7501 | 1.6219 | 28 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.7286 | 1 | 1.51742 / 52.42 | element 1 |
| 2 | 19.5918 | 0.15 | 1.55389 / 38.09 | element 2 |
| 3 | 17.4913 | 7.4525 | air |  |
| 4 | -132.5935 | 1 | 1.51823 / 58.96 | element 3 |
| 5 | 29.4829 | 5.7549 | air |  |
| 6 | 41.3914 | 2.5 | 1.76182 / 26.52 | element 4 |
| 7 | 106.6932 | d7 | air |  |
| 8 | 75.4871 | 2.5 | 1.51742 / 52.42 | element 5 |
| 9 | -40.2097 | 0.1 | air |  |
| 10 | 19.4944 | 3.5 | 1.51823 / 58.96 | element 6 |
| 11 | -35.2115 | 1 | 1.74077 / 27.79 | element 7 |
| 12 | 110.7457 | d12 | air |  |
| 13 | infinity | 2.4103 | air | stop |
| 14 | -44.074 | 3 | 1.80518 / 25.43 | element 8 |
| 15 | -14.3817 | 1 | 1.7725 / 49.61 | element 9 |
| 16 | 42.8437 | d16 | air |  |
| 17 | -142.553 | 2.7062 | 1.51742 / 52.42 | element 10 |
| 18 | -18.5433 | 0.1 | air |  |
| 19 | 58.6387 | 4.5744 | 1.51823 / 58.96 | element 11 |
| 20 | -15.5034 | 1 | 1.80518 / 25.43 | element 12 |
| 21 | -51.5403 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 53.4 | mm | 0.214 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
