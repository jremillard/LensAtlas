# Camera lens, 19 elements, 32.095 mm, f/1.03

- lens: US12287457B2/example-5
- source: US12287457B2
- example: Example 5, TABLE-US-00017 in text.md
- type: camera lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 32.095
- f_number: 1.03
- half_field_deg: 25.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
19 elements with spherical surfaces only. The focal length is 32.095 mm at f/1.03, with a half field
of 25.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 24.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.49153 | 2 | 1.48749 / 70.24 | element 1 |
| 2 | 29.70852 | 17.353 | air |  |
| 3 | -39.46261 | 1.86 | 1.58407 / 61.77 | element 2 |
| 4 | -216.50745 | 5.05 | 1.883 / 39.22 | element 3 |
| 5 | -80.98035 | 0.213 | air |  |
| 6 | 553.37274 | 4.264 | 1.95906 / 17.47 | element 4 |
| 7 | -153.81123 | 4.004 | air |  |
| 8 | -60.2182 | 1.6 | 1.60298 / 37.7 | element 5 |
| 9 | 117.8241 | 0.843 | air |  |
| 10 | 90.81795 | 16.92 | 1.59522 / 67.73 | element 6 |
| 11 | -34.79772 | 2 | 1.95375 / 32.32 | element 7 |
| 12 | -55.45369 | 0.1 | air |  |
| 13 | 457.15507 | 3.5 | 1.9973 / 28.27 | element 8 |
| 14 | -280.37877 | 0.1 | air |  |
| 15 | 110.18055 | 8.064 | 1.59522 / 67.73 | element 9 |
| 16 | -127.59714 | 0.1 | air |  |
| 17 | 56.22705 | 3.805 | 1.59282 / 68.62 | element 10 |
| 18 | 87.06432 | 1.603 | air |  |
| 19 | 33.6174 | 8.937 | 1.81072 / 46.93 | element 11 |
| 20 | 164.66513 | 1.01 | 1.76014 / 26.99 | element 12 |
| 21 | 31.98498 | 2.761 | air |  |
| 22 | 63.7156 | 1.3 | 1.80937 / 24.53 | element 13 |
| 23 | 22.7381 | 7 | air |  |
| 24 | infinity | 7 | air | stop |
| 25 | 76.80522 | 2.5 | 1.93536 / 34.46 | element 14 |
| 26 | -566.47857 | 3.012 | air |  |
| 27 | -24.43192 | 1.2 | 1.90721 / 19.64 | element 15 |
| 28 | -99.86181 | 5.486 | 1.618 / 63.33 | element 16 |
| 29 | -28.95786 | 0.1 | air |  |
| 30 | 45.14791 | 5 | 1.96145 / 31.85 | element 17 |
| 31 | -61.04673 | 1.21 | 1.58377 / 39.62 | element 18 |
| 32 | 24.96457 | 3 | air |  |
| 33 | 66.97436 | 4.22 | 1.98945 / 29.06 | element 19 |
| 34 | -114.91948 | 11.01 | air |  |
| 35 | infinity | 2.15 | 1.54763 / 54.98 |  |
| 36 | infinity | 1.31 | air |  |
| 37 | infinity | 0.7 | 1.49784 / 54.98 |  |
| 38 | infinity | 1.048 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 32.095 | mm | 0.128 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
