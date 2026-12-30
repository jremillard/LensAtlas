# Zoom lens, 22 elements, 103 to 388.01 mm, f/4.62 to 5.83

- lens: US12164092B2/example-1
- source: US12164092B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103 to 388.01
- f_number: 4.62 to 5.83
- half_field_deg: 11.82 to 3.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 22 elements with spherical surfaces only. The
focal length is 103 to 388.01 mm at f/4.62 to 5.83, with a half field of 11.82 to 3.1 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 20 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d19 | d20 | d25 | d32 | d36 | d40 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 103 | 4.62 | 11.82 | 1.5 | 38.436 | 4.467 | 5.5 | 8.903 | 15.818 | 9.332 | 54.094086 |
| 2 | 199.99 | 4.93 | 6.02 | 50.5 | 20.665 | 15.688 | 12.051 | 5.697 | 12.443 | 5.366 | 64.599428 |
| 3 | 388.01 | 5.83 | 3.1 | 81.5 | 1.5 | 15.011 | 31.892 | 2.476 | 1.5 | 1.339 | 82.785956 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 136.3738 | 5.902 | 1.59349 / 67 | element 1 |
| 2 | 684.8851 | 0.1 | air |  |
| 3 | 133.5429 | 2.7 | 1.65412 / 39.68 | element 2 |
| 4 | 67.4672 | 1.053 | air |  |
| 5 | 67.2959 | 11.16 | 1.43385 / 95.23 | element 3 |
| 6 | -5760.2693 | d6 | air |  |
| 7 | 292.6765 | 2.683 | 1.75575 / 24.71 | element 4 |
| 8 | -198.8463 | 1.4 | 1.8044 / 39.61 | element 5 |
| 9 | 151.5821 | 3.436 | air |  |
| 10 | -163.8339 | 1.4 | 1.713 / 53.96 | element 6 |
| 11 | 41.9292 | 3.317 | 1.90366 / 31.27 | element 7 |
| 12 | 90.8103 | 2.468 | air |  |
| 13 | 206.9706 | 1.4 | 1.48749 / 70.32 | element 8 |
| 14 | 88.4713 | d14 | air |  |
| 15 | 89.7023 | 4.58 | 1.43384 / 95.16 | element 9 |
| 16 | -90.0386 | 0.154 | air |  |
| 17 | 64.6593 | 4.63 | 1.5168 / 64.13 | element 10 |
| 18 | -174.8323 | 1.3 | 1.834 / 37.18 | element 11 |
| 19 | 179.5428 | d19 | air |  |
| 20 | infinity | d20 | air | stop |
| 21 | -43.0275 | 1.594 | 1.80518 / 25.45 | element 12 |
| 22 | -80.2192 | 1.11 | air |  |
| 23 | -200.2428 | 1.3 | 1.603 / 65.44 | element 13 |
| 24 | 28.6704 | 5.593 | 1.72342 / 38.03 | element 14 |
| 25 | -1035.5903 | d25 | air |  |
| 26 | -122.1352 | 2.796 | 1.95375 / 32.32 | element 15 |
| 27 | -46.5904 | 0.311 | air |  |
| 28 | 102.1311 | 5.924 | 1.5186 / 69.89 | element 16 |
| 29 | -30.4307 | 1.3 | 1.85478 / 24.8 | element 17 |
| 30 | -199.0978 | 0.15 | air |  |
| 31 | 52.2786 | 2.363 | 1.801 / 34.92 | element 18 |
| 32 | 124.6585 | d32 | air |  |
| 33 | 62.2062 | 1.3 | 1.883 / 40.69 | element 19 |
| 34 | 27.0561 | 3.577 | air |  |
| 35 | -116.3208 | 2.165 | 1.78472 / 25.64 | element 20 |
| 36 | -50.94 | d36 | air |  |
| 37 | -56.7574 | 1.3 | 1.755 / 52.33 | element 21 |
| 38 | 62.6511 | 1.197 | air |  |
| 39 | 46.715 | 3.286 | 1.6727 / 32.18 | element 22 |
| 40 | -651.0844 | d40 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103 | mm | 0.412 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 54.09 | mm | 0.216 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 199.99 | mm | 0.8 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 64.6 | mm | 0.258 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 388.01 | mm | 1.55 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 82.79 | mm | 0.331 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
