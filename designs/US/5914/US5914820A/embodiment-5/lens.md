# Zoom lens, 12 elements, 72.5 to 48.3 mm, f/3 to 2.5

- lens: US5914820A/embodiment-5
- source: US5914820A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.5 to 48.3
- f_number: 3 to 2.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 12 elements with
spherical surfaces only. The focal length is 72.5 to 48.3 mm at f/3 to 2.5. The table gives 3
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

| position | focal length | F-number | half field (deg) | d4 | d9 | d15 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 72.5 | 3 | not given | 4 | 22.187 | 8 | 12.223835 |
| 2 | 59 | 2.7 | not given | 17.555 | 11.196 | 16 | 12.224336 |
| 3 | 48.3 | 2.5 | not given | 33.685 | 2.5 | 20 | 12.224755 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 353.937 | 3 | 1.67 / 57.07 | element 1 |
| 2 | 39.026 | 9 | air |  |
| 3 | 44.819 | 6 | 1.74 / 28.26 | element 2 |
| 4 | 60.142 | d4 | air |  |
| 5 | 141.427 | 6 | 1.62041 / 60.29 | element 3 |
| 6 | -243.152 | 1 | air |  |
| 7 | 92.373 | 6 | 1.62041 / 60.29 | element 4 |
| 8 | -49.728 | 2 | 1.84666 / 23.82 | element 5 |
| 9 | -100.052 | d9 | air |  |
| 10 | 50.851 | 5 | 1.77551 / 37.9 | element 6 |
| 11 | -495.255 | 2 | air |  |
| 12 | -1256.708 | 2 | 1.5168 / 64.2 | element 7 |
| 13 | 34.318 | 8 | air |  |
| 14 | -48.476 | 3 | 1.58144 / 40.89 | element 8 |
| 15 | 67.229 | d15 | air |  |
| 16 | -224.53 | 3 | 1.80518 / 25.43 | element 9 |
| 17 | 93.882 | 12 | 1.62041 / 60.29 | element 10 |
| 18 | -49.708 | 0.1 | air |  |
| 19 | 191.651 | 6 | 1.62041 / 60.29 | element 11 |
| 20 | -194.438 | 0.1 | air |  |
| 21 | 73.204 | 6 | 1.62041 / 60.29 | element 12 |
| 22 | 329.202 | 5 | air |  |
| 23 | infinity | 40 | 1.5168 / 64.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.5 | mm | 0.29 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 59 | mm | 0.236 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 48.3 | mm | 0.193 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
