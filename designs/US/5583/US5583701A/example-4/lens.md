# Zoom lens, 17 elements, 35.301 to 79.949 mm, f/2.83

- lens: US5583701A/example-4
- source: US5583701A
- example: Example 4, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.301 to 79.949
- f_number: 2.83
- half_field_deg: 31.5 to 15.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 17 elements with
spherical surfaces only. The focal length is 35.301 to 79.949 mm at f/2.83, with a half field of
31.5 to 15.14 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d14 | d21 | d29 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 35.301 | 2.83 | 31.5 | 1.3 | 12.456 | 13.021 | 2.382 | 42.755863 |
| 2 | 54.063 | 2.83 | 21.8 | 8.938 | 6.165 | 5.906 | 18.109 | 42.758341 |
| 3 | 79.949 | 2.83 | 15.14 | 17.213 | 1.032 | 1.097 | 28.263 | 42.755717 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 199.9427 | 2.5113 | 1.80518 / 25.43 | element 1 |
| 2 | 74.6133 | 7.0204 | 1.6968 / 56.49 | element 2 |
| 3 | -236.6553 | 0.0858 | air |  |
| 4 | 36.9653 | 5.1241 | 1.497 / 81.61 | element 3 |
| 5 | 77.7651 | d5 | air |  |
| 6 | 83.1832 | 1.7538 | 1.835 / 42.7 | element 4 |
| 7 | 21.4614 | 4.3122 | air |  |
| 8 | 302.9515 | 1.8175 | 1.734 / 51.49 | element 5 |
| 9 | 36.085 | 2.847 | 1.84666 / 23.88 | element 6 |
| 10 | 70.9384 | 3.5658 | air |  |
| 11 | -27.7646 | 1.6712 | 1.6779 / 55.33 | element 7 |
| 12 | 263.6521 | 0.0928 | air |  |
| 13 | 85.7595 | 2.6072 | 1.80518 / 25.43 | element 8 |
| 14 | -93.3607 | d14 | air |  |
| 15 | infinity | 0.999 | air | stop |
| 16 | 200.6828 | 2.5817 | 1.835 / 42.7 | element 9 |
| 17 | -79.8061 | 0.0971 | air |  |
| 18 | 70.9512 | 2.7429 | 1.835 / 42.7 | element 10 |
| 19 | -208.6636 | 3.0497 | air |  |
| 20 | -37.0252 | 1.8928 | 1.7618 / 27.11 | element 11 |
| 21 | -342.4607 | d21 | air |  |
| 22 | 86.4438 | 4.5619 | 1.835 / 42.7 | element 12 |
| 23 | -78.0725 | 1.742 | air |  |
| 24 | -2498.2162 | 2.8438 | 1.80518 / 25.43 | element 13 |
| 25 | 42.6368 | 2.1854 | air |  |
| 26 | 146.042 | 4.6011 | 1.81554 / 44.36 | element 14 |
| 27 | -37.2472 | 0.3298 | air |  |
| 28 | -39.0081 | 1.55 | 1.874 / 35.26 | element 15 |
| 29 | -98.121 | d29 | air |  |
| 30 | 121.635 | 4.9551 | 1.7432 / 49.31 | element 16 |
| 31 | -64.4333 | 2.0409 | air |  |
| 32 | -40.8893 | 2.0542 | 1.80518 / 25.43 | element 17 |
| 33 | -78.4896 | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.301 | mm | 0.141 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 54.063 | mm | 0.216 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 79.949 | mm | 0.32 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
