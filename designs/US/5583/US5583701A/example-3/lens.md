# Zoom lens, 17 elements, 35.601 to 79.05 mm, f/2.83

- lens: US5583701A/example-3
- source: US5583701A
- example: Example 3, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.601 to 79.05
- f_number: 2.83
- half_field_deg: 31.3 to 15.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 17 elements with
spherical surfaces only. The focal length is 35.601 to 79.05 mm at f/2.83, with a half field of 31.3
to 15.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d23 | d29 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 35.601 | 2.83 | 31.3 | 1.279 | 12.538 | 12.471 | 0.917 | 47.557212 |
| 2 | 54.07 | 2.83 | 21.8 | 9.058 | 6.229 | 5.628 | 16.51 | 47.556794 |
| 3 | 79.05 | 2.83 | 15.3 | 16.445 | 1.136 | 1.109 | 28.783 | 47.557198 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 218.557 | 2.5422 | 1.80518 / 25.43 | element 1 |
| 2 | 84.1572 | 6.7382 | 1.6968 / 55.52 | element 2 |
| 3 | -230.5255 | 0.0918 | air |  |
| 4 | 37.3048 | 4.9232 | 1.497 / 81.61 | element 3 |
| 5 | 82.9354 | d5 | air |  |
| 6 | 62.92 | 1.4993 | 1.835 / 42.7 | element 4 |
| 7 | 20.0449 | 4.2085 | air |  |
| 8 | 225.7844 | 1.7232 | 1.6935 / 53.23 | element 5 |
| 9 | 31.4396 | 2.6638 | 1.84666 / 23.78 | element 6 |
| 10 | 74.5326 | 3.42 | air |  |
| 11 | -27.1285 | 1.6891 | 1.713 / 53.84 | element 7 |
| 12 | 353.863 | 0.1089 | air |  |
| 13 | 76.6478 | 2.5639 | 1.80518 / 25.43 | element 8 |
| 14 | -173.3464 | d14 | air |  |
| 15 | infinity | 1.2772 | air | stop |
| 16 | 433.6572 | 2.389 | 1.835 / 42.7 | element 9 |
| 17 | -71.0382 | 0.1086 | air |  |
| 18 | 116.1507 | 2.6843 | 1.816 / 46.62 | element 10 |
| 19 | -170.0833 | 3.0544 | air |  |
| 20 | -30.9104 | 1.775 | 1.7552 / 27.51 | element 11 |
| 21 | -95.5078 | 0.1162 | air |  |
| 22 | -112.6316 | 1.9464 | 1.72916 / 54.68 | element 12 |
| 23 | -61.4769 | d23 | air |  |
| 24 | 73.1082 | 3.9188 | 1.81554 / 44.36 | element 13 |
| 25 | -84.3937 | 1.7591 | air |  |
| 26 | -207.4139 | 2.7455 | 1.80518 / 25.43 | element 14 |
| 27 | 44.7671 | 2.4011 | air |  |
| 28 | 399.8591 | 3.8987 | 1.72 / 50.25 | element 15 |
| 29 | -57.7058 | d29 | air |  |
| 30 | 233.4767 | 4.6768 | 1.744 / 44.73 | element 16 |
| 31 | -65.6745 | 1.9648 | air |  |
| 32 | -41.3567 | 1.9029 | 1.80518 / 25.43 | element 17 |
| 33 | -64.0681 | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.601 | mm | 0.142 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 54.07 | mm | 0.216 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 79.05 | mm | 0.316 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
