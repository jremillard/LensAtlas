# Zoom lens, 17 elements, 40.2 to 59.8 mm, f/2.2 to 2.1

- lens: US5416639A/embodiment-6
- source: US5416639A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 40.2 to 59.8
- f_number: 2.2 to 2.1
- half_field_deg: 28.3 to 14.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 17 elements with
spherical surfaces only. The focal length is 40.2 to 59.8 mm at f/2.2 to 2.1, with a half field of
28.3 to 14.85 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d15 | d23 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 40.2 | 2.2 | 28.3 | 17.698 | 2.031 | 7.034 | 39.703089 |
| 2 | 50.1 | not given | not given | 8.738 | 10.66 | 5.254 | 41.557635 |
| 3 | 59.8 | 2.1 | 14.85 | 2.261 | 17.707 | 2.087 | 45.005894 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4687.3004 | 1.0659 | 1.834 / 37.16 | element 1 |
| 2 | 45.8358 | 3.8079 | air |  |
| 3 | 229.7202 | 1.6132 | 1.59551 / 39.21 | element 2 |
| 4 | 83.4386 | 0.5371 | air |  |
| 5 | 52.4821 | 4.6611 | 1.84666 / 23.78 | element 3 |
| 6 | 501.6307 | 2.9855 | air |  |
| 7 | -74.9661 | 1.1233 | 1.53113 / 62.44 | element 4 |
| 8 | 145.107 | 1.3367 | 1.74 / 28.29 | element 5 |
| 9 | 165.9146 | d9 | air |  |
| 10 | 141.5455 | 5.1678 | 1.8061 / 40.95 | element 6 |
| 11 | -73.496 | 0.6914 | air |  |
| 12 | 65.2771 | 1.5768 | 1.834 / 37.16 | element 7 |
| 13 | 43.8078 | 9.1667 | 1.6968 / 55.52 | element 8 |
| 14 | -43.8874 | 1.72 | 1.84666 / 23.78 | element 9 |
| 15 | -615.6574 | d15 | air |  |
| 16 | infinity | 4.1118 | air | stop |
| 17 | 93.4452 | 2.4287 | 1.80518 / 25.43 | element 10 |
| 18 | 47.9971 | 1.4966 | air |  |
| 19 | 30.8331 | 3.4154 | 1.53172 / 48.9 | element 11 |
| 20 | 99.3872 | 2.4598 | air |  |
| 21 | -39.9044 | 1.4714 | 1.60311 / 60.7 | element 12 |
| 22 | 23.8495 | 3.3323 | 1.84666 / 23.78 | element 13 |
| 23 | 54.76 | d23 | air |  |
| 24 | -3276.4132 | 1.3122 | 1.80518 / 25.43 | element 14 |
| 25 | 54.6188 | 0.5381 | air |  |
| 26 | 96.7077 | 1.2188 | 1.84666 / 23.78 | element 15 |
| 27 | 44.4318 | 6.933 | 1.6228 / 57.06 | element 16 |
| 28 | -30.754 | 0.063 | air |  |
| 29 | 69.34 | 5.9497 | 1.8061 / 40.95 | element 17 |
| 30 | -2091.2177 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40.2 | mm | 0.161 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 50.1 | mm | 0.2 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 59.8 | mm | 0.239 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the patent prints 2ω = 29.7 degrees for position 3. It does not fit the focal length and
  may be a misprint.
