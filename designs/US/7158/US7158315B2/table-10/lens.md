# Zoom lens, 17 elements, 71.4 to 294 mm, f/4.1 to 5.79

- lens: US7158315B2/table-10
- source: US7158315B2
- example: Table 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.4 to 294
- f_number: 4.1 to 5.79
- half_field_deg: 11.25 to 2.72
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 17 elements with
spherical surfaces only. The focal length is 71.4 to 294 mm at f/4.1 to 5.79, with a half field of
11.25 to 2.72 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d30 |
|---|---|---|---|---|---|---|
| 1 | 71.4 | 4.1 | 11.25 | 2 | 32.45495 | 40.625648 |
| 2 | 134.9 | 4.28 | 5.875 | 31.41839 | 19.43707 | 47.412521 |
| 3 | 294 | 5.79 | 2.72 | 42.84564 | 2 | 80.627046 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 485.2517 | 3.3856 | 1.51633 / 64.14 | element 1 |
| 2 | -485.2517 | 16.01875 | air |  |
| 3 | 74.6948 | 2.5 | 1.761821 / 26.52 | element 2 |
| 4 | 50.2473 | 8.5338 | 1.48749 / 70.23 | element 3 |
| 5 | -397.6433 | d5 | air |  |
| 6 | -445.5319 | 1.4 | 1.772499 / 49.6 | element 4 |
| 7 | 121.5057 | 1.7612 | air |  |
| 8 | -139.8007 | 1.4 | 1.772499 / 49.6 | element 5 |
| 9 | 31.4033 | 4.4544 | 1.84666 / 23.78 | element 6 |
| 10 | 195.169 | 2.3037 | air |  |
| 11 | -63.002 | 1.4 | 1.772499 / 49.6 | element 7 |
| 12 | 863.7974 | d12 | air |  |
| 13 | 209.2396 | 3.4957 | 1.733997 / 51.47 | element 8 |
| 14 | -78.5539 | 0.2 | air |  |
| 15 | 53.301 | 6.1013 | 1.496999 / 81.54 | element 9 |
| 16 | -47.6905 | 1.4 | 1.800999 / 34.97 | element 10 |
| 17 | 743.9564 | 0.2 | air |  |
| 18 | 31.2964 | 4.0974 | 1.603112 / 60.64 | element 11 |
| 19 | 86.8951 | 12.4001 | air |  |
| 20 | infinity | 1 | air | stop |
| 21 | 67.3937 | 1.3 | 1.84666 / 23.78 | element 12 |
| 22 | 26.7354 | 5.4922 | 1.48749 / 70.23 | element 13 |
| 23 | -88.9999 | 5.5185 | air |  |
| 24 | 1974.4906 | 3.7052 | 1.761821 / 26.52 | element 14 |
| 25 | -26.6771 | 1.2 | 1.772499 / 49.6 | element 15 |
| 26 | 26.6771 | 3.2607 | air |  |
| 27 | 29.4872 | 3.9533 | 1.639799 / 34.47 | element 16 |
| 28 | -93.8522 | 2.2384 | air |  |
| 29 | -21.946 | 1.2 | 1.772499 / 49.6 | element 17 |
| 30 | -59.2566 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.4 | mm | 0.286 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 134.9 | mm | 0.54 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 294 | mm | 1.18 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: Abbe numbers.
