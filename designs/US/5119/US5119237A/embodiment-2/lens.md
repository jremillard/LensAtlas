# Zoom lens, 11 elements, 9.27 to 52.38 mm, f/1.56 to 2.31

- lens: US5119237A/embodiment-2
- source: US5119237A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.27 to 52.38
- f_number: 1.56 to 2.31
- half_field_deg: 24.4 to 4.63
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 11 elements with
spherical surfaces only. The focal length is 9.27 to 52.38 mm at f/1.56 to 2.31, with a half field
of 24.4 to 4.63 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d10 | d17 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 9.27 | 1.56 | 24.4 | 1 | 19.946 | 11.038 | 6.989 | 1.37059 |
| 2 | 22.035 | not given | not given | 12.502 | 8.444 | 6.749 | 11.279 | 1.369897 |
| 3 | 52.38 | 2.31 | 4.635 | 19.946 | 1 | 0.732 | 17.295 | 1.370221 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.3524 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 19.2969 | 0.16 | air |  |
| 3 | 19.8317 | 5.7 | 1.6968 / 55.52 | element 2 |
| 4 | 159.5293 | d4 | air |  |
| 5 | 96.748 | 0.9 | 1.834 / 37.16 | element 3 |
| 6 | 11.228 | 3.2 | air |  |
| 7 | -17.3804 | 0.8 | 1.63854 / 55.38 | element 4 |
| 8 | 16.8698 | 3.2 | 1.84666 / 23.78 | element 5 |
| 9 | -73.6884 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 41.7164 | 3.1 | 1.6968 / 55.52 | element 6 |
| 12 | -39.8526 | 0.2 | air |  |
| 13 | 18.2916 | 3.3 | 1.60311 / 60.7 | element 7 |
| 14 | 664.719 | 1 | air |  |
| 15 | -29.5242 | 1 | 1.84666 / 23.78 | element 8 |
| 16 | 36.9394 | 3.4 | 1.6968 / 55.52 | element 9 |
| 17 | -30.8119 | d17 | air |  |
| 18 | 23.5455 | 1 | 1.801 / 34.97 | element 10 |
| 19 | 9.162 | 1 | air |  |
| 20 | 14.0184 | 3 | 1.7495 / 35.27 | element 11 |
| 21 | -106.8065 | 1.8 | air |  |
| 22 | infinity | 1.6 | 1.51633 / 64.15 |  |
| 23 | infinity | 4.4 | 1.54771 / 62.83 |  |
| 24 | infinity | 2.6 | air |  |
| 25 | infinity | 0.6 | 1.51633 / 64.15 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.27 | mm | 0.0371 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 22.035 | mm | 0.0881 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 52.38 | mm | 0.21 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
