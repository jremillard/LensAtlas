# Zoom lens, 17 elements, 71.4 to 294 mm, f/3.99 to 5.8

- lens: US7158315B2/table-13
- source: US7158315B2
- example: Table 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.4 to 294
- f_number: 3.99 to 5.8
- half_field_deg: 11.3 to 2.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 17 elements with
spherical surfaces only. The focal length is 71.4 to 294 mm at f/3.99 to 5.8, with a half field of
11.3 to 2.71 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 26.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d30 |
|---|---|---|---|---|---|---|
| 1 | 71.4 | 3.99 | 11.3 | 2.06047 | 27.97643 | 55.738059 |
| 2 | 134.9 | 4.07 | 5.87 | 33.56902 | 18.33799 | 57.285035 |
| 3 | 294 | 5.8 | 2.715 | 45.0369 | 2 | 87.737381 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 435.2356 | 3.5738 | 1.51633 / 64.14 | element 1 |
| 2 | -435.2356 | 13.51363 | air |  |
| 3 | 65.0718 | 2.5 | 1.761821 / 26.52 | element 2 |
| 4 | 44.2697 | 9.2741 | 1.48749 / 70.23 | element 3 |
| 5 | -463.128 | d5 | air |  |
| 6 | -312.433 | 1.4 | 1.772499 / 49.6 | element 4 |
| 7 | 89.0862 | 1.9706 | air |  |
| 8 | -89.6775 | 1.4 | 1.772499 / 49.6 | element 5 |
| 9 | 27.3391 | 4.2567 | 1.84666 / 23.78 | element 6 |
| 10 | 234.4984 | 1.8028 | air |  |
| 11 | -63.7183 | 1.4 | 1.772499 / 49.6 | element 7 |
| 12 | 421.2241 | d12 | air |  |
| 13 | 128.9757 | 3.6394 | 1.743198 / 49.34 | element 8 |
| 14 | -65.2871 | 0.2 | air |  |
| 15 | 45.1211 | 6.2141 | 1.496999 / 81.54 | element 9 |
| 16 | -34.9173 | 1.4 | 1.80384 / 33.89 | element 10 |
| 17 | 179.4381 | 0.2 | air |  |
| 18 | 28.1967 | 3.1441 | 1.58913 / 61.13 | element 11 |
| 19 | 51.4191 | 3.2906 | air |  |
| 20 | 61.2265 | 1.3 | 1.84666 / 23.78 | element 12 |
| 21 | 41.2033 | 4.3881 | 1.48749 / 70.23 | element 13 |
| 22 | -71.4444 | 3 | air |  |
| 23 | 2400.8873 | 2.8952 | 1.805181 / 25.42 | element 14 |
| 24 | -34.5253 | 1.2 | 1.762001 / 40.1 | element 15 |
| 25 | 43.6975 | 3 | air |  |
| 26 | infinity | 10.7331 | air | stop |
| 27 | 109.9589 | 2.6855 | 1.647689 / 33.79 | element 16 |
| 28 | -56.7968 | 1.643 | air |  |
| 29 | -21.1003 | 1.2 | 1.719995 / 50.23 | element 17 |
| 30 | -54.1165 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.4 | mm | 0.286 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 134.9 | mm | 0.54 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 294 | mm | 1.18 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: Abbe numbers.
