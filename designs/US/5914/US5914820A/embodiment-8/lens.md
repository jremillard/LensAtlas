# Zoom lens, 13 elements, 72.5 to 48.3 mm, f/2.97 to 2.5

- lens: US5914820A/embodiment-8
- source: US5914820A
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.5 to 48.3
- f_number: 2.97 to 2.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 13 elements with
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
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d16 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 72.5 | 2.97 | not given | 3 | 27.02 | 9 | 10.012841 |
| 2 | 59 | 2.67 | not given | 14.021 | 13.556 | 18 | 10.012438 |
| 3 | 48.3 | 2.5 | not given | 27.381 | 2.5 | 23 | 10.012315 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.778 | 3 | 1.62041 / 60.29 | element 1 |
| 2 | 30.825 | 12 | air |  |
| 3 | 216.839 | 2.5 | 1.62041 / 60.29 | element 2 |
| 4 | 56.974 | 0.1 | air |  |
| 5 | 37.959 | 8 | 1.80518 / 25.43 | element 3 |
| 6 | 57.233 | d6 | air |  |
| 7 | 57.243 | 2 | 1.54072 / 47.22 | element 4 |
| 8 | 37.025 | 2 | air |  |
| 9 | 48.64 | 8 | 1.67 / 57.07 | element 5 |
| 10 | -33.005 | 2 | 1.80518 / 25.43 | element 6 |
| 11 | -68.624 | d11 | air |  |
| 12 | 48.268 | 8 | 1.77551 / 37.9 | element 7 |
| 13 | -97.939 | 2 | 1.5168 / 64.2 | element 8 |
| 14 | 36.343 | 8 | air |  |
| 15 | -79.997 | 3 | 1.7552 / 27.51 | element 9 |
| 16 | 56.233 | d16 | air |  |
| 17 | -697.141 | 3 | 1.80518 / 25.43 | element 10 |
| 18 | 266.732 | 12 | 1.62041 / 60.29 | element 11 |
| 19 | -59.377 | 0.1 | air |  |
| 20 | 259.666 | 7 | 1.62041 / 60.29 | element 12 |
| 21 | -218.211 | 0.1 | air |  |
| 22 | 68.286 | 9 | 1.62041 / 60.29 | element 13 |
| 23 | 474.59 | 5 | air |  |
| 24 | infinity | 40 | 1.5168 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.5 | mm | 0.29 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 59 | mm | 0.236 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 48.3 | mm | 0.193 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text of the patent prints "-59.3.77" for radius 19. With -59.377 all three focal lengths
  follow to the last printed digit. It also prints 6.029 as the Abbe number of element 12. All other
  elements of index 1.62041 have 60.29, so 60.29 is used.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
