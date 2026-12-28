# Zoom lens, 20 elements, 51.499 to 145.442 mm, f/2.88 to 2.9

- lens: US9411138B2/embodiment-5
- source: US9411138B2
- example: Embodiment 5, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 51.499 to 145.442
- f_number: 2.88 to 2.9
- half_field_deg: 7.74 to 2.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Telephoto zoom lens system and
electronic apparatus including the same". It has 20 elements with spherical surfaces only. The focal
length is 51.499 to 145.442 mm at f/2.88 to 2.9, with a half field of 7.74 to 2.8 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d18 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 51.499 | 2.88 | 7.735 | 2 | 7.333526 | 17.87887 | 23.610714 | 15.187889 |
| 2 | 76.273 | 2.89 | 5.29 | 17.493831 | 6.830669 | 14.032617 | 12.334585 | 15.319298 |
| 3 | 145.442 | 2.9 | 2.8 | 32.987661 | 12.843617 | 3.670559 | 1.124376 | 15.384787 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.29 | 1.8 | 1.80518 / 25.46 | element 1 |
| 2 | 51.806 | 8.5 | 1.497 / 81.61 | element 2 |
| 3 | 1000 | 0.1 | air |  |
| 4 | 61.882 | 7.23 | 1.618 / 63.39 | element 3 |
| 5 | infinity | d5 | air |  |
| 6 | -1000 | 4.06 | 1.90366 / 31.31 | element 4 |
| 7 | -43.708 | 1.5 | 1.7433 / 49.22 | element 5 |
| 8 | 53.017 | 2.446 | air |  |
| 9 | -113.796 | 1.3 | 1.7725 / 49.62 | element 6 |
| 10 | 23.696 | 5 | 1.84666 / 23.78 | element 7 |
| 11 | 141.786 | d11 | air |  |
| 12 | -40 | 1 | 1.6968 / 55.46 | element 8 |
| 13 | 114.513 | d13 | air |  |
| 14 | infinity | 3 | 1.7725 / 49.62 | element 9 |
| 15 | -62.941 | 0.1 | air |  |
| 16 | 64.631 | 6.02 | 1.58913 / 61.25 | element 10 |
| 17 | -36.408 | 1.3 | 1.84666 / 23.78 | element 11 |
| 18 | -196.199 | d18 | air |  |
| 19 | infinity | 2 | air | stop |
| 20 | 44.428 | 4.78 | 1.497 / 81.61 | element 12 |
| 21 | -113.06 | 0.1 | air |  |
| 22 | 35.352 | 3.5 | 1.7725 / 49.62 | element 13 |
| 23 | 40.79 | d23 | air |  |
| 24 | -140.85 | 2.7 | 1.84666 / 23.78 | element 14 |
| 25 | -28.045 | 0.8 | 1.72342 / 37.99 | element 15 |
| 26 | 28.045 | 3.027 | air |  |
| 27 | 51.806 | 3.29 | 1.76182 / 26.61 | element 16 |
| 28 | infinity | 0.1 | air |  |
| 29 | 82.335 | 5.8 | 1.497 / 81.61 | element 17 |
| 30 | -20.505 | 1 | 1.84666 / 23.78 | element 18 |
| 31 | infinity | 2.021 | air |  |
| 32 | 58.168 | 4.2 | 1.84666 / 23.78 | element 19 |
| 33 | -58.168 | 1.2 | 1.744 / 44.9 | element 20 |
| 34 | 248.572 | 30.115 | air |  |
| 35 | infinity | 2 | 1.5168 / 64.2 |  |
| 36 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.499 | mm | 0.206 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 76.273 | mm | 0.305 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 145.442 | mm | 0.582 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
