# Zoom lens, 20 elements, 8 to 138.38 mm, f/1.85 to 2.65

- lens: US8824062B2/example-2
- source: US8824062B2
- example: Example 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8 to 138.38
- f_number: 1.85 to 2.65
- half_field_deg: 36.59 to 2.24
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 20
elements with spherical surfaces only. The focal length is 8 to 138.38 mm at f/1.85 to 2.65, with a
half field of 36.59 to 2.24 degrees. The table gives 3 positions.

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
| 1 | 8 | 1.85 | 36.585 | 0.75 | 42.71 | 10 |
| 2 | 33.26 | 1.85 | 9.08 | 31.64 | 7.52 | 14.3 |
| 3 | 138.38 | 2.65 | 2.24 | 43.88 | 8.3 | 1.29 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -145.7504 | 1.767 | 1.755199 / 27.5 | element 1 |
| 2 | 226.865 | 12.117 | air |  |
| 3 | 437.886 | 10.063 | 1.433871 / 95.2 | element 2 |
| 4 | -99.6687 | 6.271 | air |  |
| 5 | 151.7725 | 8.667 | 1.433871 / 95.2 | element 3 |
| 6 | -158.7771 | 0.12 | air |  |
| 7 | 44.4457 | 10 | 1.59522 / 67.7 | element 4 |
| 8 | 242.4168 | d8 | air |  |
| 9 | 43.5353 | 0.8 | 2.001003 / 29.1 | element 5 |
| 10 | 12.9702 | 5.72 | air |  |
| 11 | -62.7634 | 0.8 | 1.882997 / 40.8 | element 6 |
| 12 | 54.1691 | 1.281 | air |  |
| 13 | 184.0151 | 5.707 | 1.808095 / 22.8 | element 7 |
| 14 | -12.591 | 0.8 | 1.834807 / 42.7 | element 8 |
| 15 | 198.3882 | 0.12 | air |  |
| 16 | 28.6678 | 2.506 | 1.620411 / 60.3 | element 9 |
| 17 | 118.4885 | d17 | air |  |
| 18 | -27.7821 | 0.81 | 1.772499 / 49.6 | element 10 |
| 19 | 96.0813 | 2.192 | 1.95906 / 17.5 | element 11 |
| 20 | -316.389 | d20 | air |  |
| 21 | infinity | 1.76 | air | stop |
| 22 | -229.7556 | 3.712 | 1.882997 / 40.8 | element 12 |
| 23 | -34.4068 | 2.291 | air |  |
| 24 | 70.1113 | 6.434 | 1.51633 / 64.1 | element 13 |
| 25 | -26.6554 | 0.8 | 1.882997 / 40.8 | element 14 |
| 26 | -120.3603 | 30.319 | air |  |
| 27 | 74.2288 | 5.975 | 1.518229 / 58.9 | element 15 |
| 28 | -37.9544 | 0.12 | air |  |
| 29 | 70.3221 | 4.519 | 1.59522 / 67.7 | element 16 |
| 30 | -43.2892 | 0.8 | 1.882997 / 40.8 | element 17 |
| 31 | 31.8868 | 1.996 | air |  |
| 32 | 61.1426 | 7.876 | 1.59522 / 67.7 | element 18 |
| 33 | -16.7679 | 1.156 | 1.882997 / 40.8 | element 19 |
| 34 | -74.0798 | 6.681 | air |  |
| 35 | 292.0314 | 5.033 | 1.6779 / 55.3 | element 20 |
| 36 | -34.3381 | 0 | air |  |
| 37 | infinity | 33 | 1.608589 / 46.4 |  |
| 38 | infinity | 13.2 | 1.516329 / 64.1 |  |
| 39 | infinity | 10.372 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 33.26 | mm | 0.133 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 138.38 | mm | 0.554 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
