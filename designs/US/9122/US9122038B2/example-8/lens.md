# Camera lens, 13 elements, 1 mm, f/1.9

- lens: US9122038B2/example-8
- source: US9122038B2
- example: Example 8, TABLE-US-00022 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.9
- half_field_deg: 18.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging apparatus". It has
13 elements with spherical surfaces only. The focal length is 1 mm at f/1.9, with a half field of
18.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.96444 | 0.1084 | 1.7725 / 49.6 | element 1 |
| 2 | -3.96444 | 0.00916 | air |  |
| 3 | 1.05829 | 0.07426 | 1.51633 / 64.14 | element 2 |
| 4 | 0.61932 | 0.2162 | air |  |
| 5 | -0.98827 | 0.03239 | 1.51633 / 64.14 | element 3 |
| 6 | 0.82374 | 0.13117 | air |  |
| 7 | 3.4722 | 0.23003 | 1.7725 / 49.6 | element 4 |
| 8 | -0.48018 | 0.03269 | 1.72047 / 34.71 | element 5 |
| 9 | -1.76214 | 0.00638 | air |  |
| 10 | infinity | 0.00187 | air |  |
| 11 | 0.5909 | 0.27661 | 1.804 / 46.58 | element 6 |
| 12 | 2.48519 | 0.0643 | 1.673 / 38.15 | element 7 |
| 13 | 0.50638 | 0.17457 | air |  |
| 14 | infinity | 0.23925 | air | stop |
| 15 | -20.34951 | 0.04971 | 1.755 / 52.32 | element 8 |
| 16 | -1.3152 | 0.0664 | air |  |
| 17 | -0.43128 | 0.05185 | 1.59551 / 39.24 | element 9 |
| 18 | 7.25317 | 0.12526 | 1.497 / 81.54 | element 10 |
| 19 | -0.57728 | 0.00417 | air |  |
| 20 | -3.62464 | 0.09119 | 1.59522 / 67.74 | element 11 |
| 21 | -0.95142 | 0.00592 | air |  |
| 22 | 4.00138 | 0.03549 | 1.673 / 38.15 | element 12 |
| 23 | 0.94623 | 0.11662 | 1.7725 / 49.6 | element 13 |
| 24 | -4.01703 | 0.62324 | air |  |
| 25 | infinity | 0.09196 | 1.5168 / 64.2 |  |
| 26 | infinity | 0.03997 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
