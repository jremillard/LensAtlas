# Zoom lens, 21 elements, 51.232 to 145.394 mm, f/2.87 to 2.85

- lens: US8824057B2/embodiment-1
- source: US8824057B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 51.232 to 145.394
- f_number: 2.87 to 2.85
- half_field_deg: 7.77 to 2.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Telephoto zoom lens system and
photographing apparatus having the same". It has 21 elements with spherical surfaces only. The focal
length is 51.232 to 145.394 mm at f/2.87 to 2.85, with a half field of 7.77 to 2.8 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 20 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d14 | d19 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 51.232 | 2.87 | 7.77 | 2.06 | 21.105581 | 22.336643 | 6 |
| 2 | 76.363 | not given | 5.285 | 16.910997 | 15.711455 | 12.579772 | 6.3 |
| 3 | 145.394 | 2.85 | 2.8 | 31.761994 | 2.005624 | 12.145747 | 5.588859 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 122.31 | 2 | 1.8061 / 33.27 | element 1 |
| 2 | 53.362 | 7.72 | 1.48749 / 70.44 | element 2 |
| 3 | 444.274 | 0.1 | air |  |
| 4 | 85.639 | 5.5 | 1.48749 / 70.44 | element 3 |
| 5 | 301.165 | 0.1 | air |  |
| 6 | 60.663 | 7.9 | 1.497 / 81.61 | element 4 |
| 7 | -496.555 | d7 | air |  |
| 8 | infinity | 1 | 1.6968 / 55.46 | element 5 |
| 9 | 33.092 | 3.756 | air |  |
| 10 | -65.199 | 1 | 1.7725 / 49.62 | element 6 |
| 11 | 30.164 | 4.83 | 1.84666 / 23.78 | element 7 |
| 12 | -349.974 | 1.794 | air |  |
| 13 | -43.054 | 1 | 1.6968 / 55.46 | element 8 |
| 14 | -446.234 | d14 | air |  |
| 15 | -227.824 | 3 | 1.713 / 53.94 | element 9 |
| 16 | -57.775 | 0.1 | air |  |
| 17 | 66.707 | 6.11 | 1.56883 / 56.04 | element 10 |
| 18 | -44.938 | 1 | 1.84666 / 23.78 | element 11 |
| 19 | -151.305 | d19 | air |  |
| 20 | infinity | 1.5 | air | stop |
| 21 | 34.955 | 5 | 1.497 / 81.61 | element 12 |
| 22 | infinity | 0.1 | air |  |
| 23 | 37.428 | 4.5 | 1.83481 / 42.72 | element 13 |
| 24 | 41.536 | d24 | air |  |
| 25 | infinity | 3.66 | 1.7552 / 27.53 | element 14 |
| 26 | -40.657 | 1 | 1.58144 / 40.89 | element 15 |
| 27 | 59.714 | 3.899 | air |  |
| 28 | -212.739 | 1 | 1.713 / 53.94 | element 16 |
| 29 | 40.152 | 2.899 | air |  |
| 30 | 134.158 | 2.58 | 1.67003 / 47.2 | element 17 |
| 31 | -61.715 | 0.1 | air |  |
| 32 | 44.038 | 5.43 | 1.497 / 81.61 | element 18 |
| 33 | -25.258 | 2 | 1.84666 / 23.78 | element 19 |
| 34 | 65.279 | 4.942 | air |  |
| 35 | 49.057 | 3.34 | 1.92286 / 20.88 | element 20 |
| 36 | -233.149 | 4.345 | air |  |
| 37 | -33.155 | 1.5 | 1.6968 / 55.46 | element 21 |
| 38 | -51.112 | 29.992776 | air |  |
| 39 | infinity | 2.8 | 1.5168 / 64.2 |  |
| 40 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.232 | mm | 0.205 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 76.363 | mm | 0.305 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 145.394 | mm | 0.582 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
