# Zoom lens, 13 elements, 83 to 234 mm, f/4.6 to 5.78

- lens: US6266189B1/embodiment-1
- source: US6266189B1
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 83 to 234
- f_number: 4.6 to 5.78
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system having an image blur compensating
function". It has 13 elements with spherical surfaces only. The focal length is 83 to 234 mm at
f/4.6 to 5.78. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d20 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 83 | 4.6 | not given | 3.3 | 2 | 20.453 | 19.811 | 29.185719 |
| 2 | 160 | 5.81 | not given | 26.272 | 4 | 4.949 | 9.14 | 54.140933 |
| 3 | 234 | 5.78 | not given | 39.846 | 6 | 1 | 0.9 | 67.82877 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.345 | 1.7 | 1.61293 / 36.96 | element 1 |
| 2 | 48.265 | 6.46 | 1.4931 / 83.58 | element 2 |
| 3 | -1091.036 | 0.1 | air |  |
| 4 | 57.984 | 3.82 | 1.4931 / 83.58 | element 3 |
| 5 | 810.051 | d5 | air |  |
| 6 | -73.346 | 1.83 | 1.713 / 53.93 | element 4 |
| 7 | 34.239 | 3 | air |  |
| 8 | 39.6 | 2.75 | 1.67339 / 29.25 | element 5 |
| 9 | -3349.859 | 2 | air |  |
| 10 | -35.714 | 1.215 | 1.51728 / 69.43 | element 6 |
| 11 | -29.097 | d11 | air |  |
| 12 | -24.999 | 1.215 | 1.51728 / 69.43 | element 7 |
| 13 | -30.588 | d13 | air | stop |
| 14 | infinity | 1.38 | air |  |
| 15 | 60.43 | 1.3 | 1.84666 / 23.82 | element 8 |
| 16 | 26.308 | 2.46 | air |  |
| 17 | 41.552 | 2.84 | 1.5168 / 64.2 | element 9 |
| 18 | -115.365 | 0.4 | air |  |
| 19 | 36.133 | 4.55 | 1.5168 / 64.2 | element 10 |
| 20 | -42.506 | d20 | air |  |
| 21 | 214.395 | 1.08 | 1.713 / 53.93 | element 11 |
| 22 | 23.976 | 1.54 | air |  |
| 23 | -181.698 | 3.48 | 1.67339 / 29.25 | element 12 |
| 24 | -18.797 | 1.13 | 1.7545 / 51.57 | element 13 |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 83 | mm | 0.332 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 160 | mm | 0.64 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 234 | mm | 0.936 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
