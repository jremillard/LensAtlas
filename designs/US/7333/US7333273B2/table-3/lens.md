# Zoom lens, 12 elements, 18.5 to 53.4 mm, f/3.6

- lens: US7333273B2/table-3
- source: US7333273B2
- example: Table 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 53.4
- f_number: 3.6
- half_field_deg: 1.64
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, imaging apparatus and method for
varying focal length". It has 12 elements with spherical surfaces only. The focal length is 18.5 to
53.4 mm at f/3.6, with a half field of 1.64 degrees. The table gives 3 positions.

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
| 1 | 18.5 | 3.6 | 1.635 | 34.4246 | 1.8235 | 9.2265 | 38.49992 |
| 2 | 35 | 3.6 | 1.635 | 9.4609 | 6.0609 | 4.9953 | 13.0089 |
| 3 | 53.4 | 3.6 | 1.635 | 1.1 | 9.2463 | 1.7982 | 28 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.7025 | 1 | 1.6727 / 32.11 | element 1 |
| 2 | 20.1309 | 0.15 | 1.55389 / 38.09 | element 2 |
| 3 | 18.0307 | 7.882 | air |  |
| 4 | -67.9454 | 1 | 1.51633 / 64.14 | element 3 |
| 5 | 33.0065 | 5.1397 | air |  |
| 6 | 49.5584 | 3.2468 | 1.84666 / 23.78 | element 4 |
| 7 | 256.707 | d7 | air |  |
| 8 | 111.0735 | 2.5188 | 1.58144 / 40.75 | element 5 |
| 9 | -40.898 | 0.1 | air |  |
| 10 | 19.5663 | 3.6188 | 1.51633 / 64.14 | element 6 |
| 11 | -42.8673 | 1 | 1.80518 / 25.43 | element 7 |
| 12 | 144.3448 | d12 | air |  |
| 13 | infinity | 3.061 | air | stop |
| 14 | -43.931 | 3 | 1.80518 / 25.43 | element 8 |
| 15 | -13.9063 | 1 | 1.7725 / 49.61 | element 9 |
| 16 | 41.4061 | d16 | air |  |
| 17 | -124.996 | 2.6553 | 1.51633 / 64.14 | element 10 |
| 18 | -18.7086 | 0.1 | air |  |
| 19 | 67.1213 | 4.5017 | 1.51633 / 64.14 | element 11 |
| 20 | -15.4403 | 1 | 1.80518 / 25.43 | element 12 |
| 21 | -46.9391 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 53.4 | mm | 0.214 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
