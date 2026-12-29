# Zoom lens, 12 elements, 72.5 to 48.3 mm, f/2.97 to 2.5

- lens: US5914820A/embodiment-2
- source: US5914820A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.5 to 48.3
- f_number: 2.97 to 2.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 12 elements with
spherical surfaces only. The focal length is 72.5 to 48.3 mm at f/2.97 to 2.5. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d15 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 72.5 | 2.97 | not given | 3 | 28.414 | 16 | 9.350354 |
| 2 | 59 | 2.67 | not given | 19.075 | 13.967 | 23 | 9.350085 |
| 3 | 48.3 | 2.5 | not given | 38.744 | 2.5 | 30 | 9.349662 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 189.613 | 2.5 | 1.62041 / 60.29 | element 1 |
| 2 | 51.922 | 8.5 | air |  |
| 3 | 186.604 | 2.5 | 1.62041 / 60.29 | element 2 |
| 4 | 44.973 | 2 | air |  |
| 5 | 43.578 | 6.5 | 1.70055 / 30.11 | element 3 |
| 6 | 100.517 | d6 | air |  |
| 7 | 32.614 | 2.1 | 1.54072 / 47.22 | element 4 |
| 8 | 29.614 | 4 | air |  |
| 9 | 54.769 | 8 | 1.67 / 57.07 | element 5 |
| 10 | -39.193 | 2 | 1.80518 / 25.43 | element 6 |
| 11 | -87.819 | d11 | air |  |
| 12 | 46.438 | 6 | 1.7552 / 27.51 | element 7 |
| 13 | 65.485 | 5 | air |  |
| 14 | -1037.119 | 3 | 1.65446 / 33.86 | element 8 |
| 15 | 46.889 | d15 | air |  |
| 16 | -99.666 | 2.5 | 1.65446 / 33.86 | element 9 |
| 17 | 141.044 | 4 | air |  |
| 18 | -1537.137 | 8 | 1.62041 / 60.29 | element 10 |
| 19 | -54.444 | 0.1 | air |  |
| 20 | 124.089 | 7 | 1.62041 / 60.29 | element 11 |
| 21 | -303.463 | 0.1 | air |  |
| 22 | 60.69 | 7 | 1.62041 / 60.29 | element 12 |
| 23 | 184.018 | 5 | air |  |
| 24 | infinity | 40 | 1.5168 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.5 | mm | 0.29 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 59 | mm | 0.236 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 48.3 | mm | 0.193 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
