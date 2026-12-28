# Zoom lens, 17 elements, 71.4 to 294 mm, f/3.98 to 5.83

- lens: US7158315B2/table-1
- source: US7158315B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.4 to 294
- f_number: 3.98 to 5.83
- half_field_deg: 17.13 to 4.09
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 17 elements with
spherical surfaces only. The focal length is 71.4 to 294 mm at f/3.98 to 5.83, with a half field of
17.13 to 4.09 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d20 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 71.4 | 3.98 | 17.13 | 1.5 | 26.95417 | 15.26706 | 45.821429 |
| 2 | 135.2 | 4.42 | 8.785 | 30.16863 | 16.63929 | 15.23225 | 54.270281 |
| 3 | 294 | 5.83 | 4.095 | 45.04078 | 1 | 16.01169 | 80.821503 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 401.1292 | 3.432 | 1.51633 / 64.14 | element 1 |
| 2 | -401.1292 | 13.96876 | air |  |
| 3 | 73.712 | 1.8 | 1.72825 / 28.46 | element 2 |
| 4 | 49.4588 | 9.2239 | 1.496999 / 81.54 | element 3 |
| 5 | -634.7712 | d5 | air |  |
| 6 | -569.6277 | 1.4 | 1.804 / 46.57 | element 4 |
| 7 | 65.813 | 2.947 | air |  |
| 8 | -66.3802 | 1.4 | 1.743198 / 49.34 | element 5 |
| 9 | 37.4535 | 4.4348 | 1.84666 / 23.78 | element 6 |
| 10 | -157.1502 | 1.2424 | air |  |
| 11 | -56.4033 | 1.4 | 1.804 / 46.57 | element 7 |
| 12 | 457.6562 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 174.8883 | 4.0762 | 1.639999 / 60.08 | element 8 |
| 15 | -54.3627 | 0.2 | air |  |
| 16 | 52.6528 | 6.0766 | 1.496999 / 81.54 | element 9 |
| 17 | -40.7675 | 1.4 | 1.800999 / 34.97 | element 10 |
| 18 | 1440.7843 | 0.2 | air |  |
| 19 | 33.5705 | 3.5534 | 1.58913 / 61.13 | element 11 |
| 20 | 93.9894 | d20 | air |  |
| 21 | 479.6438 | 1.4 | 1.84666 / 23.78 | element 12 |
| 22 | 43.7293 | 4.5629 | 1.522494 / 59.84 | element 13 |
| 23 | -51.1261 | 3 | air |  |
| 24 | 1129.8061 | 3.6174 | 1.721507 / 29.23 | element 14 |
| 25 | -22.8122 | 1.4 | 1.717004 / 47.93 | element 15 |
| 26 | 29.6916 | 4.4859 | air |  |
| 27 | 35.911 | 3.4607 | 1.647689 / 33.79 | element 16 |
| 28 | -167.9338 | 4.3753 | air |  |
| 29 | -22.4279 | 1.4 | 1.804 / 46.57 | element 17 |
| 30 | -45.1019 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.4 | mm | 0.286 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 135.2 | mm | 0.541 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 294 | mm | 1.18 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: Abbe numbers.
