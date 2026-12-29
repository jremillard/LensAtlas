# Zoom lens, 11 elements, 9 to 27 mm, f/2

- lens: US4906079A/embodiment-29
- source: US4906079A
- example: Embodiment 29, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9 to 27
- f_number: 2
- half_field_deg: 25 to 8.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 11 elements with
spherical surfaces only. The focal length is 9 to 27 mm at f/2, with a half field of 25 to 8.8
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d10 | d12 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 9 | 2 | 25 | 0.719 | 0.8 | 15.081 | 1.016207 |
| 2 | 15.59 | 2 | not given | 7.961 | 1.717 | 6.923 | 1.016023 |
| 3 | 27 | 2 | 8.8 | 13.642 | 0.8 | 2.158 | 1.016139 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.5996 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 31.9263 | 0.14 | air |  |
| 3 | 33.1041 | 4.5 | 1.6968 / 55.52 | element 2 |
| 4 | 680.2278 | 0.15 | air |  |
| 5 | 28.6763 | 3.6 | 1.6968 / 55.52 | element 3 |
| 6 | 140.14 | d6 | air |  |
| 7 | 42.008 | 0.9 | 1.6968 / 55.52 | element 4 |
| 8 | 8.9088 | 4 | air |  |
| 9 | -13.2258 | 0.9 | 1.6968 / 55.52 | element 5 |
| 10 | 41.2699 | d10 | air |  |
| 11 | 21.3044 | 2.2 | 1.84666 / 23.78 | element 6 |
| 12 | -591.7647 | d12 | air |  |
| 13 | infinity | 3.5 | air | stop |
| 14 | 18.6173 | 7.3195 | 1.834 / 37.16 | element 7 |
| 15 | -58.9205 | 0.6 | air |  |
| 16 | -14.3913 | 1 | 1.84666 / 23.78 | element 8 |
| 17 | -183.9003 | 2.8441 | air |  |
| 18 | 293.7792 | 1 | 1.84666 / 23.78 | element 9 |
| 19 | 23.4601 | 0.5 | air |  |
| 20 | 61.8945 | 3.8 | 1.6968 / 55.52 | element 10 |
| 21 | -17.4002 | 0.15 | air |  |
| 22 | 23.6654 | 4.2 | 1.6968 / 55.52 | element 11 |
| 23 | -39.1894 | 5 | air |  |
| 24 | infinity | 7.9 | 1.51633 / 64.15 |  |
| 25 | infinity | 5.1 | 1.54771 / 62.83 |  |
| 26 | infinity | 1.2 | 1.51633 / 64.15 |  |
| 27 | infinity | 0.9 | air |  |
| 28 | infinity | 0.7 | 1.51633 / 64.15 |  |
| 29 | infinity | 0.31 | air |  |
| 30 | infinity | 0.6 | 1.48749 / 70.2 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.051 | printed | lens table of Embodiment 29 in text.md |
| f_2 | focal length | position 2 | 15.59 | mm | 0.0624 | printed | lens table of Embodiment 29 in text.md |
| f_3 | focal length | position 3 | 27 | mm | 0.108 | printed | lens table of Embodiment 29 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
