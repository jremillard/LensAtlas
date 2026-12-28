# Zoom lens, 14 elements, 4.57 to 89.1 mm, f/1.65 to 2.88

- lens: US8630045B2/example-1
- source: US8630045B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 4.57 to 89.1
- f_number: 1.65 to 2.88
- half_field_deg: 36.6 to 2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujifilm Corporation from the patent "Zoom lens and imaging apparatus". It has 14
elements with spherical surfaces only. The focal length is 4.57 to 89.1 mm at f/1.65 to 2.88, with a
half field of 36.6 to 2 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d15 | d20 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 4.57 | 1.65 | 36.6 | 0.9 | 48.33 | 15.51 | 8.33 |
| 2 | 89.1 | 2.88 | 2 | 46.49 | 2.74 | 17.52 | 6.31 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 495.8662 | 2 | 1.805181 / 25.42 | element 1 |
| 2 | 61.8722 | 5.22 | air |  |
| 3 | 254.3889 | 4.3 | 1.496999 / 81.54 | element 2 |
| 4 | -149.6168 | 0.1 | air |  |
| 5 | 74.0147 | 5.5 | 1.48749 / 70.23 | element 3 |
| 6 | -4649.767 | 0.1 | air |  |
| 7 | 47.5 | 6.2 | 1.712995 / 53.87 | element 4 |
| 8 | 758.7485 | d8 | air |  |
| 9 | 83.6319 | 0.8 | 1.882997 / 40.76 | element 5 |
| 10 | 9.4908 | 4.5 | air |  |
| 11 | -39.0578 | 0.7 | 1.834807 / 42.71 | element 6 |
| 12 | 31.8462 | 0.2 | air |  |
| 13 | 18.1423 | 3.81 | 1.808095 / 22.76 | element 7 |
| 14 | -38.1685 | 0.75 | 1.834807 / 42.71 | element 8 |
| 15 | 1688.8852 | d15 | air |  |
| 16 | infinity | 3.5 | air | stop |
| 17 | 91.4644 | 2 | 1.84666 / 23.78 | element 9 |
| 18 | -63.7798 | 4.01 | air |  |
| 19 | -20.0399 | 0.8 | 2.000694 / 25.46 | element 10 |
| 20 | -29.0203 | d20 | air |  |
| 21 | 43.0687 | 3 | 1.603112 / 60.64 | element 11 |
| 22 | -49.273 | 0.1 | air |  |
| 23 | 44.3302 | 0.8 | 1.84666 / 23.78 | element 12 |
| 24 | 16.0677 | 4.21 | 1.496999 / 81.54 | element 13 |
| 25 | -123.4309 | 0.1 | air |  |
| 26 | 27.1428 | 3 | 1.754999 / 52.32 | element 14 |
| 27 | 87.0734 | d27 | air |  |
| 28 | infinity | 12.8 | 1.701546 / 41.1 |  |
| 29 | infinity | 3.55 | 1.516798 / 64.2 |  |
| 30 | infinity | 2.21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.57 | mm | 0.0183 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 89.1 | mm | 0.356 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
