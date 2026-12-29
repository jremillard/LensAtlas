# Zoom lens, 13 elements, 72.4 to 48.3 mm, f/3.08 to 2.5

- lens: US5914820A/embodiment-10
- source: US5914820A
- example: Embodiment 10, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.4 to 48.3
- f_number: 3.08 to 2.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 13 elements with
spherical surfaces only. The focal length is 72.4 to 48.3 mm at f/3.08 to 2.5. The table gives 3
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

| position | focal length | F-number | half field (deg) | d6 | d11 | d17 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 72.4 | 3.08 | not given | 3 | 29.014 | 8 | 17.981334 |
| 2 | 59 | 2.76 | not given | 14.138 | 13.668 | 17 | 17.981714 |
| 3 | 48.3 | 2.5 | not given | 27.401 | 1.5 | 20 | 17.981734 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.229 | 3.8 | 1.67 / 57.07 | element 1 |
| 2 | 32.831 | 11.3 | air |  |
| 3 | 136.958 | 3.2 | 1.62041 / 60.29 | element 2 |
| 4 | 55.928 | 0.1 | air |  |
| 5 | 37.783 | 6 | 1.70055 / 30.11 | element 3 |
| 6 | 54.629 | d6 | air |  |
| 7 | 50.009 | 2.1 | 1.54072 / 47.2 | element 4 |
| 8 | 38.289 | 4 | air |  |
| 9 | 52.228 | 8 | 1.67 / 57.07 | element 5 |
| 10 | -44.828 | 2 | 1.80518 / 25.43 | element 6 |
| 11 | -84.69 | d11 | air |  |
| 12 | 70.349 | 8.5 | 1.80518 / 25.43 | element 7 |
| 13 | -70.474 | 1 | air |  |
| 14 | -59.794 | 2.4 | 1.6398 / 34.55 | element 8 |
| 15 | 65.314 | 6.5 | air |  |
| 16 | -82.655 | 2.4 | 1.80518 / 25.43 | element 9 |
| 17 | 108.628 | d17 | air |  |
| 18 | -86.86 | 3.2 | 1.80518 / 25.43 | element 10 |
| 19 | 193.127 | 2 | air |  |
| 20 | 1109.632 | 11.5 | 1.62041 / 60.29 | element 11 |
| 21 | -46.724 | 0.1 | air |  |
| 22 | 126.117 | 8.5 | 1.62041 / 60.29 | element 12 |
| 23 | -176.025 | 0.1 | air |  |
| 24 | 75.118 | 8.5 | 1.62041 / 60.29 | element 13 |
| 25 | 571.811 | 5 | air |  |
| 26 | infinity | 41.2 | 1.5168 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.4 | mm | 0.29 | printed | lens table of Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 59 | mm | 0.236 | printed | lens table of Embodiment 10 in text.md |
| f_3 | focal length | position 3 | 48.3 | mm | 0.193 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
