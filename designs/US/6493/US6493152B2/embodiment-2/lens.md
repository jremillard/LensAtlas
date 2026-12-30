# Zoom projection lens, 18 elements, 0.8 to 1.1 mm, f/2.7 to 3.3

- lens: US6493152B2/embodiment-2
- source: US6493152B2
- example: Embodiment 2, in text.md
- type: zoom projection lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 0.8 to 1.1
- f_number: 2.7 to 3.3
- half_field_deg: 26.7 to 20.1
- wavelength_um: 0.5461
- reading: program

## Description

A zoom projection lens by Fuji Photo Optical Co., Ltd. from the patent "Wide converter lens". It has
18 elements with spherical surfaces only. The focal length is 0.8 to 1.1 mm at f/2.7 to 3.3, with a
half field of 26.7 to 20.1 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 22. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d17 | d21 | d24 | d26 | d37 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.8 | 2.7 | 26.7 | 0.491 | 1.14 | 0.292 | 0.277 | 0.308413 |
| 2 | 1.1 | 3.3 | 20.1 | 0.249 | 0.755 | 0.726 | 0.47 | 0.30381 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.449 | 0.235 | 1.72794 / 37.7 | element 1 |
| 2 | -34.943 | 0.041 | air |  |
| 3 | 5.923 | 0.167 | 1.80811 / 46.3 | element 2 |
| 4 | 1.395 | 0.468 | air |  |
| 5 | 1.469 | 0.203 | 1.70442 / 29.9 | element 3 |
| 6 | 2.38 | 0.423 | air |  |
| 7 | -2.023 | 0.156 | 1.83932 / 36.9 | element 4 |
| 8 | -4.096 | 0.031 | air |  |
| 9 | 41.689 | 0.267 | 1.51825 / 63.9 | element 5 |
| 10 | -1.348 | 0.157 | 1.81087 / 40.7 | element 6 |
| 11 | -1.867 | 0.031 | air |  |
| 12 | 3.881 | 0.203 | 1.51872 / 64 | element 7 |
| 13 | -3.881 | 0.046 | air |  |
| 14 | 6.608 | 0.062 | 1.51872 / 64 | element 8 |
| 15 | 0.96 | 0.256 | air |  |
| 16 | -1.249 | 0.053 | 1.51872 / 64 | element 9 |
| 17 | 1.538 | d17 | air |  |
| 18 | infinity | 0.138 | 1.77621 / 49.3 | element 10 |
| 19 | -1.791 | 0.006 | air |  |
| 20 | 1.514 | 0.103 | 1.70557 / 41 | element 11 |
| 21 | 2.633 | d21 | air |  |
| 22 | 3.952 | 0.041 | 1.69417 / 30.8 | element 12 |
| 23 | 0.928 | 0.127 | 1.77621 / 49.3 | element 13 |
| 24 | -3.463 | d24 | air |  |
| 25 | 1.295 | 0.044 | 1.81264 / 25.2 | element 14 |
| 26 | 0.863 | d26 | air |  |
| 27 | -0.535 | 0.059 | 1.85504 / 23.6 | element 15 |
| 28 | -1.359 | 0.197 | 1.71615 / 53.6 | element 16 |
| 29 | -0.705 | 0.006 | air |  |
| 30 | 9.248 | 0.177 | 1.71615 / 53.6 | element 17 |
| 31 | -1.753 | 0.314 | air |  |
| 32 | 2.803 | 0.132 | 1.81264 / 25.2 | element 18 |
| 33 | -22.951 | 0 | air |  |
| 34 | infinity | 0.719 | 1.51825 / 63.8 |  |
| 35 | infinity | 0.084 | air |  |
| 36 | infinity | 0.094 | 1.51825 / 63.8 |  |
| 37 | infinity | d37 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.8 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 1.1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the diaphragm is between the eleventh and the twelfth element. It does
  not say where.
- The patent prints the lens from the screen side: the object is the screen.
