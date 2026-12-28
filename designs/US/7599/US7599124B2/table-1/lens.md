# Zoom lens, 18 elements, 71.5 to 194 mm, f/2.88

- lens: US7599124B2/table-1
- source: US7599124B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.5 to 194
- f_number: 2.88
- half_field_deg: 17.5 to 6.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "Telephoto zoom lens". It has 18 elements with
spherical surfaces only. The focal length is 71.5 to 194 mm at f/2.88, with a half field of 17.5 to
6.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 24.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d16 | d21 |
|---|---|---|---|---|---|---|
| 1 | 71.5 | 2.88 | 17.5 | 1.196 | 32.139 | 12.812 |
| 2 | 117.4 | 2.88 | 10.4 | 23.894 | 20.845 | 1.408 |
| 3 | 194 | 2.88 | 6.2 | 37.806 | 2.041 | 6.3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 336.3205 | 2 | 1.7859 / 43.9 | element 1 |
| 2 | 78.4246 | 10.582 | 1.48749 / 70.4 | element 2 |
| 3 | -1004.7183 | 20.101 | air |  |
| 4 | 87.2384 | 2 | 1.69895 / 30.1 | element 3 |
| 5 | 66.6285 | 11.387 | 1.48749 / 70.4 | element 4 |
| 6 | -2110.656 | 0.2 | air |  |
| 7 | 114.6596 | 7.805 | 1.497 / 81.6 | element 5 |
| 8 | -532.5578 | d8 | air |  |
| 9 | -495.1986 | 4.174 | 1.84666 / 23.8 | element 6 |
| 10 | -67.151 | 1.2 | 1.64 / 60.2 | element 7 |
| 11 | 88.0318 | 2.754 | air |  |
| 12 | -233.3123 | 1.2 | 1.64 / 60.2 | element 8 |
| 13 | 51.9905 | 3.044 | 1.84666 / 23.8 | element 9 |
| 14 | 97.6171 | 4.178 | air |  |
| 15 | -66.3984 | 1.2 | 1.7859 / 43.9 | element 10 |
| 16 | 178.6227 | d16 | air |  |
| 17 | 2391.1738 | 3.258 | 1.8061 / 40.7 | element 11 |
| 18 | -100.7101 | 0.2 | air |  |
| 19 | 132.6524 | 5.852 | 1.497 / 81.6 | element 12 |
| 20 | -61.1716 | 1.2 | 1.84666 / 23.8 | element 13 |
| 21 | -160.2407 | d21 | air |  |
| 22 | 34.6669 | 7.041 | 1.497 / 81.6 | element 14 |
| 23 | 391.7479 | 1.927 | air |  |
| 24 | infinity | 9.645 | air | stop |
| 25 | -162.8613 | 1.2 | 1.62004 / 36.3 | element 15 |
| 26 | 141.754 | 22.815 | air |  |
| 27 | 267.9086 | 3.303 | 1.834 / 37.3 | element 16 |
| 28 | -99.3972 | 9.536 | air |  |
| 29 | -27.1236 | 1.2 | 1.8061 / 33.3 | element 17 |
| 30 | -77.3739 | 0.433 | air |  |
| 31 | 80.0747 | 4.025 | 1.62004 / 36.3 | element 18 |
| 32 | -293.117 | 46.696 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.5 | mm | 0.286 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 117.4 | mm | 0.47 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 194 | mm | 0.776 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- The aberration charts give an image height of 14.5 mm, which does not agree with these field
  angles (they correspond to about 22 mm).
