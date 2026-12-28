# Camera lens, 20 elements, 18.852 mm, f/2.66

- lens: US10168513B2/example-2
- source: US10168513B2
- example: Example 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.852
- f_number: 2.66
- half_field_deg: 38.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 20
elements with spherical surfaces only. The focal length is 18.852 mm at f/2.66, with a half field of
38.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 29.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.2347 | 2.3 | 2.001 / 29.13 | element 1 |
| 2 | 35.78947 | 12.731 | air |  |
| 3 | -159.0383 | 2.199 | 1.90043 / 37.37 | element 2 |
| 4 | 106.64171 | 9.965 | air |  |
| 5 | 68.89785 | 4.026 | 1.72018 / 27.1 | element 3 |
| 6 | 108.88536 | 10.803 | air |  |
| 7 | -521.31279 | 3.703 | 1.58864 / 69.19 | element 4 |
| 8 | -120.73054 | 7.236 | air |  |
| 9 | 116.44845 | 2.2 | 1.80127 / 27.16 | element 5 |
| 10 | 52.39928 | 13.319 | 1.52233 / 77.29 | element 6 |
| 11 | -73.28829 | 0.12 | air |  |
| 12 | 63.70101 | 3.537 | 1.88243 / 40.82 | element 7 |
| 13 | 132.10539 | 1.153 | air |  |
| 14 | 54.00777 | 4.196 | 1.57131 / 71.52 | element 8 |
| 15 | 287.09824 | 0.623 | air |  |
| 16 | 73.8346 | 1.199 | 1.9 / 33.01 | element 9 |
| 17 | 22.63769 | 5.89 | air |  |
| 18 | -43.20111 | 1.2 | 1.59282 / 68.62 | element 10 |
| 19 | 51.32314 | 0.12 | air |  |
| 20 | 37.26063 | 4.317 | 1.9 / 23.07 | element 11 |
| 21 | -63.84021 | 3.384 | air |  |
| 22 | -33.92273 | 2 | 1.89879 / 37.68 | element 12 |
| 23 | 264.90729 | 25.164 | air |  |
| 24 | 103.60879 | 1.05 | 1.9 / 35.82 | element 13 |
| 25 | 30.20395 | 6.093 | 1.47565 / 88.42 | element 14 |
| 26 | -85.42533 | 0.15 | air |  |
| 27 | 44.88548 | 3.177 | 1.9 / 38 | element 15 |
| 28 | 212.80129 | 17.483 | air |  |
| 29 | infinity | 9.291 | air | stop |
| 30 | 64.18568 | 3.074 | 1.89999 / 38 | element 16 |
| 31 | -338.70465 | 9.583 | air |  |
| 32 | 82.91454 | 1.215 | 1.74935 / 29.32 | element 17 |
| 33 | 23.17418 | 6.762 | 1.497 / 81.54 | element 18 |
| 34 | -61.71318 | 1.566 | air |  |
| 35 | 50.42563 | 10.01 | 1.497 / 81.54 | element 19 |
| 36 | -22.03001 | 3 | 1.98635 / 30.12 | element 20 |
| 37 | 103.79307 | 0 | air |  |
| 38 | infinity | 2.3 | 1.51633 / 64.14 |  |
| 39 | infinity | 24.283 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.852 | mm | 0.0754 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
