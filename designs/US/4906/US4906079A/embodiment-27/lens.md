# Zoom lens, 11 elements, 12.5 to 62.5 mm, f/2

- lens: US4906079A/embodiment-27
- source: US4906079A
- example: Embodiment 27, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.5 to 62.5
- f_number: 2
- half_field_deg: 24.9 to 6.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 11 elements with
spherical surfaces only. The focal length is 12.5 to 62.5 mm at f/2, with a half field of 24.9 to
6.25 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 | d12 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 12.5 | 2 | 24.9 | 0.7 | 1 | 48.88 | 6.522187 |
| 2 | 27.95 | 2 | not given | 28.113 | 4.166 | 18.3 | 6.521973 |
| 3 | 62.5 | 2 | 6.25 | 48.28 | 0.8 | 1.5 | 6.518825 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.7365 | 2.2 | 1.80518 / 25.43 | element 1 |
| 2 | 60.2967 | 0.11 | air |  |
| 3 | 60.9794 | 10.6 | 1.60311 / 60.7 | element 2 |
| 4 | -472.8215 | 0.15 | air |  |
| 5 | 63.5129 | 3.6 | 1.6968 / 55.52 | element 3 |
| 6 | 97.2342 | d6 | air |  |
| 7 | 44.5902 | 1 | 1.7859 / 44.18 | element 4 |
| 8 | 18.9648 | 6 | air |  |
| 9 | -29.5488 | 1 | 1.7725 / 49.66 | element 5 |
| 10 | 66.4946 | d10 | air |  |
| 11 | 53.4995 | 3.3 | 1.84666 / 23.78 | element 6 |
| 12 | -114.1554 | d12 | air |  |
| 13 | infinity | 9 | air | stop |
| 14 | 19.4606 | 6 | 1.7859 / 44.18 | element 7 |
| 15 | -75.1103 | 0.64 | air |  |
| 16 | -33.8034 | 1.2 | 1.85026 / 32.28 | element 8 |
| 17 | 21.5338 | 7.5431 | air |  |
| 18 | -6552.5276 | 3.9 | 1.6968 / 55.52 | element 9 |
| 19 | -25.5156 | 0.15 | air |  |
| 20 | 35.4568 | 5.8 | 1.6968 / 55.52 | element 10 |
| 21 | -30 | 1 | 1.69895 / 30.12 | element 11 |
| 22 | -430.3189 | 2 | air |  |
| 23 | infinity | 9.8 | 1.51633 / 64.15 |  |
| 24 | infinity | 7.35 | 1.54771 / 62.83 |  |
| 25 | infinity | 1 | 1.51633 / 64.15 |  |
| 26 | infinity | 0.3 | air |  |
| 27 | infinity | 6.2 | 1.60311 / 60.7 |  |
| 28 | infinity | 0.9 | air |  |
| 29 | infinity | 1.7 | 1.51633 / 64.15 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.5 | mm | 0.051 | printed | lens table of Embodiment 27 in text.md |
| f_2 | focal length | position 2 | 27.95 | mm | 0.112 | printed | lens table of Embodiment 27 in text.md |
| f_3 | focal length | position 3 | 62.5 | mm | 0.25 | printed | lens table of Embodiment 27 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
