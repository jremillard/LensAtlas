# Zoom projection lens, 19 elements, 0.6 to 0.82 mm, f/2.7 to 3.3

- lens: US6542310B2/embodiment-1
- source: US6542310B2
- example: Embodiment 1, in text.md
- type: zoom projection lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 0.6 to 0.82
- f_number: 2.7 to 3.3
- half_field_deg: 33.8 to 26
- wavelength_um: 0.5461
- reading: program

## Description

A zoom projection lens by Fuji Photo Optical Co., Ltd. from the patent "Wide converter lens". It has
19 elements with spherical surfaces only. The focal length is 0.6 to 0.82 mm at f/2.7 to 3.3, with a
half field of 33.8 to 26 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 23. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d18 | d22 | d25 | d27 | d38 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.6 | 2.7 | 33.8 | 0.491 | 1.14 | 0.292 | 0.277 | 0.310313 |
| 2 | 0.82 | 3.3 | 26 | 0.249 | 0.755 | 0.726 | 0.47 | 0.307348 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.097 | 0.265 | 1.52033 / 58.6 | element 1 |
| 2 | 292.804 | 0.114 | air |  |
| 3 | 2.543 | 0.167 | 1.80811 / 46.3 | element 2 |
| 4 | 1.358 | 0.409 | air |  |
| 5 | 3.931 | 0.156 | 1.69979 / 55.3 | element 3 |
| 6 | 2.056 | 0.35 | air |  |
| 7 | -3.874 | 0.235 | 1.81078 / 40.7 | element 4 |
| 8 | 1.703 | 0.36 | 1.85504 / 23.6 | element 5 |
| 9 | -17.878 | 0.537 | air |  |
| 10 | 1.825 | 0.373 | 1.48915 / 70.1 | element 6 |
| 11 | -2.007 | 0.158 | 1.85504 / 23.6 | element 7 |
| 12 | -3.945 | 0.081 | air |  |
| 13 | 3.881 | 0.203 | 1.51872 / 64 | element 8 |
| 14 | -3.881 | 0.046 | air |  |
| 15 | 6.608 | 0.062 | 1.51872 / 64 | element 9 |
| 16 | 0.96 | 0.256 | air |  |
| 17 | -1.249 | 0.053 | 1.51872 / 64 | element 10 |
| 18 | 1.538 | d18 | air |  |
| 19 | infinity | 0.138 | 1.77621 / 49.3 | element 11 |
| 20 | -1.791 | 0.006 | air |  |
| 21 | 1.514 | 0.103 | 1.70557 / 41 | element 12 |
| 22 | 2.633 | d22 | air |  |
| 23 | 3.952 | 0.041 | 1.69417 / 30.8 | element 13 |
| 24 | 0.928 | 0.127 | 1.77621 / 49.3 | element 14 |
| 25 | -3.463 | d25 | air |  |
| 26 | 1.295 | 0.044 | 1.81264 / 25.2 | element 15 |
| 27 | 0.863 | d27 | air |  |
| 28 | -0.535 | 0.059 | 1.85504 / 23.6 | element 16 |
| 29 | -1.359 | 0.197 | 1.71615 / 53.6 | element 17 |
| 30 | -0.705 | 0.006 | air |  |
| 31 | 9.248 | 0.177 | 1.71615 / 53.6 | element 18 |
| 32 | -1.753 | 0.314 | air |  |
| 33 | 2.803 | 0.132 | 1.81264 / 25.2 | element 19 |
| 34 | -22.951 | 0 | air |  |
| 35 | infinity | 0.719 | 1.51825 / 63.8 |  |
| 36 | infinity | 0.084 | air |  |
| 37 | infinity | 0.094 | 1.51825 / 63.8 |  |
| 38 | infinity | d38 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.6 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 0.82 | mm | 0.006 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the diaphragm is between the twelfth and the thirteenth element. It does
  not say where.
- The patent prints the lens from the screen side: the object is the screen.
