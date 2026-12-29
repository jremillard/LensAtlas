# Zoom lens, 18 elements, 31.7 to 101.4 mm, f/4.6 to 5.8

- lens: US5416639A/embodiment-3
- source: US5416639A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 31.7 to 101.4
- f_number: 4.6 to 5.8
- half_field_deg: 31.05 to 11.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 18 elements with
spherical surfaces only. The focal length is 31.7 to 101.4 mm at f/4.6 to 5.8, with a half field of
31.05 to 11.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 20.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d11 | d19 | d25 | d30 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 31.7 | 4.6 | 31.05 | 37.38 | 2.346 | 3.182 | 0.709 | 37.798815 |
| 2 | 61.6 | not given | not given | 14.847 | 7.769 | 7.79 | 13.147 | 37.803294 |
| 3 | 101.4 | 5.8 | 11.95 | 1.7 | 18.8 | 3.21 | 19.904 | 37.832776 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -134.508 | 0.974 | 1.8061 / 40.95 | element 1 |
| 2 | 86.134 | 2.075 | air |  |
| 3 | 1812.57 | 3.438 | 1.84666 / 23.78 | element 2 |
| 4 | -82.1858 | 2.791 | air |  |
| 5 | -2626.6621 | 0.9109 | 1.8061 / 40.95 | element 3 |
| 6 | 37.527 | 0.1566 | air |  |
| 7 | 33.7558 | 2.3717 | 1.84666 / 23.78 | element 4 |
| 8 | 51.2964 | 0.9124 | air |  |
| 9 | 87.6457 | 0.9559 | 1.51633 / 64.15 | element 5 |
| 10 | 33.6919 | 1.5749 | 1.64769 / 33.8 | element 6 |
| 11 | 36.0551 | d11 | air |  |
| 12 | 35.5343 | 1.8704 | 1.834 / 37.16 | element 7 |
| 13 | 21.8849 | 6.3337 | 1.6968 / 55.52 | element 8 |
| 14 | -72.4562 | 0.7333 | 1.84666 / 23.78 | element 9 |
| 15 | -619.0383 | 0.068 | air |  |
| 16 | 101.811 | 2.4937 | 1.6583 / 57.33 | element 10 |
| 17 | -112.8304 | 0.5208 | air |  |
| 18 | 24.464 | 2.9234 | 1.497 / 81.61 | element 11 |
| 19 | 76.6686 | d19 | air |  |
| 20 | infinity | 1.5908 | air | stop |
| 21 | -62.842 | 1.103 | 1.51821 / 65.04 | element 12 |
| 22 | 194.99 | 4.365 | air |  |
| 23 | 33.698 | 0.65 | 1.50378 / 66.81 | element 13 |
| 24 | 13.497 | 1.887 | 1.56883 / 56.34 | element 14 |
| 25 | 14.494 | d25 | air |  |
| 26 | -37.67 | 1.802 | 1.50378 / 66.81 | element 15 |
| 27 | -19.517 | 0.0133 | air |  |
| 28 | -27.795 | 3.613 | 1.51742 / 52.41 | element 16 |
| 29 | -10.676 | 0.538 | 1.834 / 37.16 | element 17 |
| 30 | -23.183 | d30 | air |  |
| 31 | -24.323 | 2.597 | 1.7847 / 26.22 | element 18 |
| 32 | -19.7 | d32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 31.7 | mm | 0.127 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 61.6 | mm | 0.246 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 101.4 | mm | 0.406 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
