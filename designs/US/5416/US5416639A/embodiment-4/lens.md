# Zoom lens, 16 elements, 24.3 to 77.7 mm, f/4.5 to 5.8

- lens: US5416639A/embodiment-4
- source: US5416639A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.3 to 77.7
- f_number: 4.5 to 5.8
- half_field_deg: 41.65 to 8.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 16 elements with
spherical surfaces only. The focal length is 24.3 to 77.7 mm at f/4.5 to 5.8, with a half field of
41.65 to 8.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d16 | d22 | d27 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 24.3 | 4.5 | 41.65 | 30.533 | 2 | 10.768 | 1.15 | 39.282376 |
| 2 | 43.6 | not given | not given | 12.899 | 5.433 | 7.588 | 18.531 | 39.720342 |
| 3 | 77.7 | 5.8 | 8.05 | 2 | 12.592 | 1.344 | 28.514 | 40.413651 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.2744 | 1 | 1.834 / 37.16 | element 1 |
| 2 | 33.0005 | 6.0916 | air |  |
| 3 | 391.8495 | 4.068 | 1.68893 / 31.08 | element 2 |
| 4 | -78.8483 | 0.12 | air |  |
| 5 | 328.1877 | 1 | 1.83481 / 42.72 | element 3 |
| 6 | 39.0346 | 2.4526 | air |  |
| 7 | 88.139 | 1.3195 | 1.497 / 81.61 | element 4 |
| 8 | 21.924 | 3.7217 | 1.84666 / 23.78 | element 5 |
| 9 | 32.4661 | d9 | air |  |
| 10 | 40.1886 | 2.3684 | 1.497 / 81.61 | element 6 |
| 11 | 71.8883 | 0.12 | air |  |
| 12 | 42.8479 | 3.1911 | 1.84666 / 23.88 | element 7 |
| 13 | 18.8614 | 4.5062 | 1.6968 / 55.52 | element 8 |
| 14 | -188.0267 | 0.12 | air |  |
| 15 | 24.9476 | 3.2335 | 1.6968 / 55.52 | element 9 |
| 16 | 2564.0158 | d16 | air |  |
| 17 | infinity | 0.6147 | air | stop |
| 18 | -147.5174 | 1.8812 | 1.84666 / 23.88 | element 10 |
| 19 | -18.8152 | 1 | 1.83481 / 42.72 | element 11 |
| 20 | 77.2279 | 0.5264 | air |  |
| 21 | -68.8248 | 1 | 1.6968 / 55.52 | element 12 |
| 22 | 27.0982 | d22 | air |  |
| 23 | 752.3348 | 3.7442 | 1.56907 / 71.3 | element 13 |
| 24 | -21.9848 | 0.12 | air |  |
| 25 | 55.3467 | 5.2307 | 1.497 / 81.61 | element 14 |
| 26 | -19.2854 | 1 | 1.834 / 37.16 | element 15 |
| 27 | -378.8459 | d27 | air |  |
| 28 | 1657.0512 | 2.7117 | 1.83481 / 42.72 | element 16 |
| 29 | -97.0075 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.3 | mm | 0.0972 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 43.6 | mm | 0.174 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 77.7 | mm | 0.311 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the patent prints 2ω = 16.1 degrees for position 3. It does not fit the focal length and
  may be a misprint.
