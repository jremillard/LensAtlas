# Zoom lens, 20 elements, 8 to 138.32 mm, f/1.85 to 2.5

- lens: US8824062B2/example-7
- source: US8824062B2
- example: Example 7, TABLE-US-00019 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8 to 138.32
- f_number: 1.85 to 2.5
- half_field_deg: 36.37 to 2.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 20
elements with spherical surfaces only. The focal length is 8 to 138.32 mm at f/1.85 to 2.5, with a
half field of 36.37 to 2.23 degrees. The table gives 3 positions.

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
| 1 | 8 | 1.85 | 36.365 | 0.76 | 44.7 | 6.86 |
| 2 | 33.24 | 1.85 | 9.025 | 31.5 | 8.8 | 12.02 |
| 3 | 138.32 | 2.5 | 2.235 | 43.68 | 7.35 | 1.29 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 184.9122 | 1.85 | 1.84666 / 23.8 | element 1 |
| 2 | 75.0028 | 22.791 | air |  |
| 3 | 69.7945 | 18.761 | 1.433871 / 95.2 | element 2 |
| 4 | -119.2499 | 0.12 | air |  |
| 5 | 39.1352 | 9.043 | 1.592399 / 68.3 | element 3 |
| 6 | 129.5047 | d6 | air |  |
| 7 | 66.864 | 0.8 | 2.0033 / 28.3 | element 4 |
| 8 | 12.1474 | 4.732 | air |  |
| 9 | -44.2172 | 0.8 | 1.882997 / 40.8 | element 5 |
| 10 | 32.2799 | 0.35 | air |  |
| 11 | 31.2885 | 5.826 | 1.808095 / 22.8 | element 6 |
| 12 | -17.2924 | 0.8 | 1.834807 / 42.7 | element 7 |
| 13 | 129.4573 | 0.12 | air |  |
| 14 | 34.5508 | 4.86 | 1.669979 / 39.3 | element 8 |
| 15 | -21.3144 | 0.12 | air |  |
| 16 | -26.0639 | 0.8 | 1.882997 / 40.8 | element 9 |
| 17 | -711.9185 | d17 | air |  |
| 18 | -28.7748 | 2.945 | 1.846609 / 23.8 | element 10 |
| 19 | -16.8284 | 0.8 | 1.816 / 46.6 | element 11 |
| 20 | -154.549 | d20 | air |  |
| 21 | infinity | 1.6 | air | stop |
| 22 | -463311.0549 | 4.178 | 1.816 / 46.6 | element 12 |
| 23 | -34.1041 | 1.186 | air |  |
| 24 | 52.6827 | 6.936 | 1.51633 / 64.1 | element 13 |
| 25 | -27.6644 | 1.2 | 1.882997 / 40.8 | element 14 |
| 26 | -201.7755 | 34.035 | air |  |
| 27 | -58.0863 | 3.092 | 1.517417 / 52.4 | element 15 |
| 28 | -29.8853 | 0.5 | air |  |
| 29 | 35.0548 | 3.727 | 1.48749 / 70.2 | element 16 |
| 30 | 117.0666 | 1.2 | 1.8061 / 33.3 | element 17 |
| 31 | 20.8337 | 1.075 | air |  |
| 32 | 22.0239 | 9.489 | 1.496999 / 81.5 | element 18 |
| 33 | -19.9464 | 1.2 | 1.882997 / 40.8 | element 19 |
| 34 | -101.3946 | 3.108 | air |  |
| 35 | 139.0809 | 5.043 | 1.595509 / 39.2 | element 20 |
| 36 | -33.7161 | 0 | air |  |
| 37 | infinity | 33 | 1.608589 / 46.4 |  |
| 38 | infinity | 13.2 | 1.516329 / 64.1 |  |
| 39 | infinity | 10.401 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8 | mm | 0.051 | printed | TABLE-US-00019 or the text next to it |
| f_2 | focal length | position 2 | 33.24 | mm | 0.133 | printed | TABLE-US-00019 or the text next to it |
| f_3 | focal length | position 3 | 138.32 | mm | 0.553 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
