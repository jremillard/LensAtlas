# Zoom lens, 13 elements, 82.6 to 234 mm, f/4.6 to 5.95

- lens: US6266189B1/embodiment-3
- source: US6266189B1
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82.6 to 234
- f_number: 4.6 to 5.95
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system having an image blur compensating
function". It has 13 elements with spherical surfaces only. The focal length is 82.6 to 234 mm at
f/4.6 to 5.95. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d9 | d13 | d20 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 82.6 | 4.6 | not given | 3.3 | 2.5 | 29.756 | 18.926 | 29.185327 |
| 2 | 160 | 5.81 | not given | 28.301 | 4 | 11.469 | 8.308 | 51.295263 |
| 3 | 234 | 5.95 | not given | 41.7 | 7.5 | 1.306 | 0.874 | 70.14755 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.9 | 1.7 | 1.61293 / 36.96 | element 1 |
| 2 | 34.284 | 6.46 | 1.4931 / 83.58 | element 2 |
| 3 | -300.89 | 0.1 | air |  |
| 4 | 63.185 | 3.82 | 1.4931 / 83.58 | element 3 |
| 5 | 98.931 | d5 | air |  |
| 6 | -74.716 | 1.83 | 1.713 / 53.93 | element 4 |
| 7 | 29.553 | 1 | air |  |
| 8 | 23.424 | 1.215 | 1.51728 / 69.43 | element 5 |
| 9 | 39.791 | d9 | air |  |
| 10 | 36.855 | 1.215 | 1.51728 / 69.43 | element 6 |
| 11 | 21.931 | 1 | air |  |
| 12 | 29.252 | 2.75 | 1.67339 / 29.25 | element 7 |
| 13 | 212.765 | d13 | air | stop |
| 14 | infinity | 1.38 | air |  |
| 15 | 62.924 | 1.3 | 1.84666 / 23.82 | element 8 |
| 16 | 28.043 | 2.46 | air |  |
| 17 | 45.986 | 2.84 | 1.5168 / 64.2 | element 9 |
| 18 | -86.763 | 0.4 | air |  |
| 19 | 32.661 | 4.55 | 1.5168 / 64.2 | element 10 |
| 20 | -50.825 | d20 | air |  |
| 21 | 149.097 | 1.08 | 1.713 / 53.93 | element 11 |
| 22 | 24.519 | 1.54 | air |  |
| 23 | -121.815 | 3.48 | 1.67339 / 29.25 | element 12 |
| 24 | -18.056 | 1.13 | 1.7545 / 51.57 | element 13 |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82.6 | mm | 0.33 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 160 | mm | 0.64 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 234 | mm | 0.936 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
