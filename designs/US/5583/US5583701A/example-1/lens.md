# Zoom lens, 16 elements, 36.15 to 76.398 mm, f/2.85

- lens: US5583701A/example-1
- source: US5583701A
- example: Example 1, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.15 to 76.398
- f_number: 2.85
- half_field_deg: 30.9 to 15.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 16 elements with
spherical surfaces only. The focal length is 36.15 to 76.398 mm at f/2.85, with a half field of 30.9
to 15.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d15 | d22 | d28 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 36.15 | 2.85 | 30.9 | 1.747 | 10.299 | 12.254 | 1.85 | 44.015538 |
| 2 | 53.999 | 2.85 | 21.8 | 8.448 | 5.154 | 5.737 | 16.227 | 44.01529 |
| 3 | 76.398 | 2.85 | 15.8 | 14.911 | 1.25 | 1.5 | 26.105 | 44.014623 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 238.1975 | 2 | 1.80518 / 25.43 | element 1 |
| 2 | 66.0466 | 8.2467 | 1.691 / 54.84 | element 2 |
| 3 | -185.9223 | 0.15 | air |  |
| 4 | 33.9942 | 5.723 | 1.497 / 81.61 | element 3 |
| 5 | 77.0448 | d5 | air |  |
| 6 | 68.9446 | 1.6 | 1.83481 / 42.72 | element 4 |
| 7 | 19.8819 | 5.1446 | air |  |
| 8 | -64.8939 | 1.5 | 1.81554 / 44.36 | element 5 |
| 9 | 31.0382 | 0.15 | air |  |
| 10 | 30.739 | 4.25 | 1.84666 / 23.88 | element 6 |
| 11 | -94.1455 | 1.6051 | air |  |
| 12 | -29.7254 | 1.5 | 1.7859 / 44.18 | element 7 |
| 13 | -4728.2119 | 0.15 | air |  |
| 14 | 106.6638 | 2.15 | 1.80518 / 25.43 | element 8 |
| 15 | -510.218 | d15 | air |  |
| 16 | infinity | 1.285 | air | stop |
| 17 | 153.138 | 3.4 | 1.83481 / 42.72 | element 9 |
| 18 | -61.6556 | 0.15 | air |  |
| 19 | 71.8428 | 3.6 | 1.6968 / 55.52 | element 10 |
| 20 | -119.973 | 2.5624 | air |  |
| 21 | -36.5138 | 1.7 | 1.7552 / 27.51 | element 11 |
| 22 | -480.4445 | d22 | air |  |
| 23 | 52.9777 | 4.55 | 1.834 / 37.16 | element 12 |
| 24 | -103.6222 | 0.15 | air |  |
| 25 | -255.4441 | 2.8583 | 1.7847 / 26.22 | element 13 |
| 26 | 37.8814 | 2.7179 | air |  |
| 27 | 816.2273 | 3.55 | 1.7725 / 49.66 | element 14 |
| 28 | -54.254 | d28 | air |  |
| 29 | 141.8157 | 5.3066 | 1.6968 / 55.52 | element 15 |
| 30 | -55.5986 | 1.8985 | air |  |
| 31 | -39.4601 | 2.5 | 1.80518 / 25.43 | element 16 |
| 32 | -79.2834 | d32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.15 | mm | 0.145 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 53.999 | mm | 0.216 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 76.398 | mm | 0.306 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
