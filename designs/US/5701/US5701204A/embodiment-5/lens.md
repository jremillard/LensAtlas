# Zoom lens, 15 elements, 103 to 388 mm, f/4.6 to 6.7

- lens: US5701204A/embodiment-5
- source: US5701204A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103 to 388
- f_number: 4.6 to 6.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 15 elements with
spherical surfaces only. The focal length is 103 to 388 mm at f/4.6 to 6.7. The table gives 3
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

| position | focal length | F-number | half field (deg) | d6 | d10 | d14 | d18 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 103 | 4.6 | not given | 6.377 | 47.254 | 4.652 | 43.462 | 39.97675 |
| 2 | 200 | 5.6 | not given | 48.377 | 28.632 | 23.273 | 29.116 | 54.325575 |
| 3 | 388 | 6.7 | not given | 78.672 | 11.93 | 39.975 | 1.567 | 81.878399 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 147.745 | 2.748 | 1.80518 / 25.43 | element 1 |
| 2 | 94.235 | 0.01 | 1.514 / 42.83 | element 2 |
| 3 | 94.235 | 7.999 | 1.48749 / 70.15 | element 3 |
| 4 | -357.606 | 0.2 | air |  |
| 5 | 110.773 | 4.984 | 1.48749 / 70.15 | element 4 |
| 6 | 440.921 | d6 | air |  |
| 7 | -75.178 | 1.422 | 1.805 / 40.97 | element 5 |
| 8 | 36.179 | 2.415 | air |  |
| 9 | 41.029 | 3.591 | 1.78472 / 25.7 | element 6 |
| 10 | 696.903 | d10 | air |  |
| 11 | -176.058 | 1.592 | 1.84666 / 23.89 | element 7 |
| 12 | 267.376 | 2.57 | air |  |
| 13 | 306.189 | 5.287 | 1.61772 / 49.82 | element 8 |
| 14 | -44.918 | d14 | air |  |
| 15 | 44.941 | 6.451 | 1.5168 / 64.2 | element 9 |
| 16 | -47.38 | 0.01 | 1.514 / 42.83 | element 10 |
| 17 | -47.38 | 1.368 | 1.834 / 37.17 | element 11 |
| 18 | -178.468 | d18 | air |  |
| 19 | 642.45 | 1.17 | 1.781 / 44.55 | element 12 |
| 20 | 40.221 | 2.01 | air |  |
| 21 | 127.407 | 1.103 | 1.7725 / 49.77 | element 13 |
| 22 | 35.214 | 0.01 | 1.514 / 42.83 | element 14 |
| 23 | 35.214 | 3.203 | 1.75 / 25.14 | element 15 |
| 24 | 111.59 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103 | mm | 0.412 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 388 | mm | 1.55 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
