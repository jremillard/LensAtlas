# Zoom lens, 16 elements, 36.17 to 131.51 mm, f/4.6 to 5.83

- lens: US5241420A/embodiment-7
- source: US5241420A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.17 to 131.51
- f_number: 4.6 to 5.83
- half_field_deg: 30.9 to 9.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 16 elements with
spherical surfaces only. The focal length is 36.17 to 131.51 mm at f/4.6 to 5.83, with a half field
of 30.9 to 9.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d27 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 36.17 | 4.6 | 30.9 | 0.7 | 15.568 | 10.086 | 4.637 | 37.924841 |
| 2 | 68.97 | not given | not given | 13.851 | 8.046 | 4.374 | 16.62 | 37.924015 |
| 3 | 131.51 | 5.83 | 9.3 | 24.531 | 0.95 | 0.806 | 27.328 | 37.927721 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.3186 | 1.729 | 1.80518 / 25.43 | element 1 |
| 2 | 47.6114 | 5.572 | 1.60311 / 60.7 | element 2 |
| 3 | -450.6904 | 0.14 | air |  |
| 4 | 32.0255 | 3.728 | 1.497 / 81.61 | element 3 |
| 5 | 80.3075 | d5 | air |  |
| 6 | 55.6792 | 1.0396 | 1.726 / 53.56 | element 4 |
| 7 | 13.4642 | 4.6595 | air |  |
| 8 | -48.08 | 0.9704 | 1.7725 / 49.66 | element 5 |
| 9 | 37.5274 | 0.1474 | air |  |
| 10 | 24.4363 | 3.1493 | 1.84666 / 23.88 | element 6 |
| 11 | -62.7688 | 0.8647 | air |  |
| 12 | -26.0611 | 0.9394 | 1.7725 / 49.66 | element 7 |
| 13 | 233946.4762 | d13 | air |  |
| 14 | infinity | 1.5966 | air | stop |
| 15 | 55.1811 | 2.0852 | 1.51821 / 65.04 | element 8 |
| 16 | -44.2646 | 0.1487 | air |  |
| 17 | 33.4277 | 3.8347 | 1.54072 / 47.2 | element 9 |
| 18 | -22.5857 | 0.9985 | 1.80518 / 25.43 | element 10 |
| 19 | 453.2581 | d19 | air |  |
| 20 | 50.5328 | 2.5458 | 1.74077 / 27.79 | element 11 |
| 21 | -122.1906 | 0.9597 | air |  |
| 22 | 36.4823 | 3.1796 | 1.80518 / 25.43 | element 12 |
| 23 | 17.5146 | 2.2036 | air |  |
| 24 | -128.7099 | 1.9994 | 1.48749 / 70.2 | element 13 |
| 25 | -35.0634 | 0.1375 | air |  |
| 26 | 17.5864 | 3.4828 | 1.53113 / 62.44 | element 14 |
| 27 | 20.1248 | d27 | air |  |
| 28 | 129.5396 | 3.3239 | 1.60342 / 38.01 | element 15 |
| 29 | -38.5744 | 1.1529 | air |  |
| 30 | -31.5131 | 1.4163 | 1.79952 / 42.24 | element 16 |
| 31 | -902.552 | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.17 | mm | 0.145 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 68.97 | mm | 0.276 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 131.51 | mm | 0.526 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
