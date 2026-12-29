# Zoom lens, 18 elements, 35.9 to 101.9 mm, f/4.6 to 5.8

- lens: US5416639A/embodiment-2
- source: US5416639A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.9 to 101.9
- f_number: 4.6 to 5.8
- half_field_deg: 34.25 to 17.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 18 elements with
spherical surfaces only. The focal length is 35.9 to 101.9 mm at f/4.6 to 5.8, with a half field of
34.25 to 17.95 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d11 | d19 | d25 | d30 | d32 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 35.9 | 4.6 | 34.25 | 3.93 | 33.96 | 5.14 | 4.86 | 2.2 | 38.720408 |
| 2 | 62.2 | not given | not given | 6.6 | 12.48 | 12.14 | 5.6 | 13.29 | 38.760723 |
| 3 | 101.9 | 5.8 | 17.95 | 2.91 | 1.5 | 22.58 | 1.1 | 22.01 | 38.682573 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1541.637 | 1.17 | 1.8044 / 39.58 | element 1 |
| 2 | 46.086 | 0.14 | air |  |
| 3 | 48.12 | 2.27 | 1.84666 / 23.78 | element 2 |
| 4 | 78.33 | d4 | air |  |
| 5 | -1570.264 | 0.97 | 1.7725 / 49.66 | element 3 |
| 6 | 45.651 | 0.176 | air |  |
| 7 | 44.071 | 2.3 | 1.84666 / 23.78 | element 4 |
| 8 | 74.47 | 0.85 | air |  |
| 9 | 54.65 | 0.89 | 1.50378 / 66.81 | element 5 |
| 10 | 35.404 | 1.31 | 1.66446 / 35.81 | element 6 |
| 11 | 38.866 | d11 | air |  |
| 12 | 57.074 | 0.85 | 1.834 / 37.16 | element 7 |
| 13 | 38.57 | 4.995 | 1.6583 / 57.33 | element 8 |
| 14 | -40.789 | 0.894 | 1.84666 / 23.78 | element 9 |
| 15 | -92.304 | 0.144 | air |  |
| 16 | 50.12 | 2 | 1.48749 / 70.2 | element 10 |
| 17 | 181.14 | 0.146 | air |  |
| 18 | 33.341 | 3.175 | 1.48749 / 70.2 | element 11 |
| 19 | -325.183 | d19 | air |  |
| 20 | infinity | 3.552 | air | stop |
| 21 | -12.882 | 1.11 | 1.5927 / 35.29 | element 12 |
| 22 | -13.183 | 2.387 | air |  |
| 23 | -418.867 | 1 | 1.741 / 52.68 | element 13 |
| 24 | 13.956 | 2.96 | 1.84666 / 23.78 | element 14 |
| 25 | 19.7 | d25 | air |  |
| 26 | 147.742 | 1.444 | 1.834 / 37.16 | element 15 |
| 27 | -123.222 | 0.2 | air |  |
| 28 | -68.897 | 4.11 | 1.497 / 81.61 | element 16 |
| 29 | -11.325 | 0.795 | 1.6668 / 33.04 | element 17 |
| 30 | -30.031 | d30 | air |  |
| 31 | -30.781 | 2.68 | 1.762 / 40.1 | element 18 |
| 32 | -22.769 | d32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.9 | mm | 0.144 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 62.2 | mm | 0.249 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 101.9 | mm | 0.408 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
