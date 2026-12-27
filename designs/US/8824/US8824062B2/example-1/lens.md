# Zoom lens, 20 elements, 8.03 to 138.9 mm, f/1.85 to 2.63

- lens: US8824062B2/example-1
- source: US8824062B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.03 to 138.9
- f_number: 1.85 to 2.63
- half_field_deg: 36.45 to 2.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 20
elements with spherical surfaces only. The focal length is 8.03 to 138.9 mm at f/1.85 to 2.63, with
a half field of 36.45 to 2.23 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d17 | d20 |
|---|---|---|---|---|---|---|
| 1 | 8.03 | 1.85 | 36.455 | 0.74 | 43.72 | 10 |
| 2 | 33.38 | 1.85 | 9.08 | 32.42 | 7.87 | 14.17 |
| 3 | 138.9 | 2.63 | 2.235 | 45.12 | 8.07 | 1.28 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -141.9228 | 1.778 | 1.755199 / 27.5 | element 1 |
| 2 | 219.9475 | 10.671 | air |  |
| 3 | 309.8431 | 10.815 | 1.433871 / 95.2 | element 2 |
| 4 | -99.6433 | 6.423 | air |  |
| 5 | 168.5436 | 7.496 | 1.496999 / 81.5 | element 3 |
| 6 | -199.969 | 0.12 | air |  |
| 7 | 44.8246 | 9.699 | 1.59522 / 67.7 | element 4 |
| 8 | 226.8464 | d8 | air |  |
| 9 | 45.0656 | 0.8 | 2.001003 / 29.1 | element 5 |
| 10 | 13.2163 | 5.542 | air |  |
| 11 | -65.1412 | 0.8 | 1.882997 / 40.8 | element 6 |
| 12 | 51.674 | 1.167 | air |  |
| 13 | 189.0046 | 5.344 | 1.808095 / 22.8 | element 7 |
| 14 | -12.7763 | 0.8 | 1.834807 / 42.7 | element 8 |
| 15 | 1106.0354 | 0.12 | air |  |
| 16 | 27.3028 | 2.22 | 1.620411 / 60.3 | element 9 |
| 17 | 73.3536 | d17 | air |  |
| 18 | -27.1314 | 0.81 | 1.772499 / 49.6 | element 10 |
| 19 | 96.3255 | 2.02 | 1.95906 / 17.5 | element 11 |
| 20 | -305.7395 | d20 | air |  |
| 21 | infinity | 1.59 | air | stop |
| 22 | -286.9926 | 3.795 | 1.834807 / 42.7 | element 12 |
| 23 | -34.0079 | 2.35 | air |  |
| 24 | 69.3024 | 6.58 | 1.51633 / 64.1 | element 13 |
| 25 | -26.5704 | 0.8 | 1.882997 / 40.8 | element 14 |
| 26 | -109.6605 | 30.155 | air |  |
| 27 | 1985.2014 | 4.909 | 1.517417 / 52.4 | element 15 |
| 28 | -32.9537 | 0.12 | air |  |
| 29 | 51.2705 | 5.415 | 1.59522 / 67.7 | element 16 |
| 30 | -36.1663 | 0.814 | 1.834807 / 42.7 | element 17 |
| 31 | 29.8376 | 1.558 | air |  |
| 32 | 46.4607 | 8.753 | 1.59522 / 67.7 | element 18 |
| 33 | -16.3624 | 0.958 | 1.882997 / 40.8 | element 19 |
| 34 | -94.5752 | 6.323 | air |  |
| 35 | 1857.1031 | 5.359 | 1.696797 / 55.5 | element 20 |
| 36 | -30.1887 | 0 | air |  |
| 37 | infinity | 33 | 1.608589 / 46.4 |  |
| 38 | infinity | 13.2 | 1.516329 / 64.1 |  |
| 39 | infinity | 10.393 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.03 | mm | 0.0321 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 33.38 | mm | 0.134 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 138.9 | mm | 0.556 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
