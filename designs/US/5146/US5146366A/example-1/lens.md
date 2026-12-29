# Zoom lens, 13 elements, 1 to 5.7 mm, f/2 to 2.3

- lens: US5146366A/example-1
- source: US5146366A
- example: Example 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.7
- f_number: 2 to 2.3
- half_field_deg: 22.62 to 4.18
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Four-group zoom lens". It has 13 elements
with spherical surfaces only. The focal length is 1 to 5.7 mm at f/2 to 2.3, with a half field of
22.62 to 4.18 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2 | 22.62 | 0.16 | 2.03 | 0.18 | 0.707781 |
| 2 | 2.5 | not given | not given | 1.32 | 0.63 | 0.42 | 0.71962 |
| 3 | 5.7 | 2.3 | 4.18 | 1.94 | 0.29 | 0.14 | 0.716101 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.783 | 0.139 | 1.80518 / 25.4 | element 1 |
| 2 | 3.398 | 0.597 | 1.62299 / 58.1 | element 2 |
| 3 | -8.323 | 0.027 | air |  |
| 4 | 2.444 | 0.375 | 1.6968 / 55.5 | element 3 |
| 5 | 6.501 | d5 | air |  |
| 6 | 5.728 | 0.111 | 1.7725 / 49.6 | element 4 |
| 7 | 1.05 | 0.271 | air |  |
| 8 | -1.301 | 0.097 | 1.7725 / 49.6 | element 5 |
| 9 | 1.302 | 0.291 | 1.80518 / 25.4 | element 6 |
| 10 | -7.266 | d10 | air |  |
| 11 | -2.342 | 0.111 | 1.6968 / 55.5 | element 7 |
| 12 | -182.651 | d12 | air |  |
| 13 | 5.105 | 0.319 | 1.6968 / 55.5 | element 8 |
| 14 | -2.243 | 0.458 | air |  |
| 15 | infinity | 0.305 | air | stop |
| 16 | 3.732 | 0.319 | 1.51742 / 52.4 | element 9 |
| 17 | -7.501 | 0.187 | air |  |
| 18 | -1.324 | 0.111 | 1.80518 / 25.4 | element 10 |
| 19 | -2.072 | 0.02 | air |  |
| 20 | 1.592 | 0.403 | 1.58913 / 61.2 | element 11 |
| 21 | -14.002 | 0.404 | air |  |
| 22 | 3.594 | 0.111 | 1.80518 / 25.4 | element 12 |
| 23 | 1.043 | 0.101 | air |  |
| 24 | 2.245 | 0.347 | 1.56732 / 42.8 | element 13 |
| 25 | -2.247 | 0.75 | air |  |
| 26 | infinity | 0.639 | 1.51633 / 64.1 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 2.5 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 5.7 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
