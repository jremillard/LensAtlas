# Zoom projection lens, 19 elements, 0.8 to 1.1 mm, f/2.7 to 3.3

- lens: US6493152B2/embodiment-1
- source: US6493152B2
- example: Embodiment 1, in text.md
- type: zoom projection lens
- elements: 19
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
19 elements with spherical surfaces only. The focal length is 0.8 to 1.1 mm at f/2.7 to 3.3, with a
half field of 26.7 to 20.1 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 24. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d19 | d23 | d26 | d28 | d39 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.8 | 2.7 | 26.7 | 0.491 | 1.14 | 0.292 | 0.277 | 0.305759 |
| 2 | 1.1 | 3.3 | 20.1 | 0.249 | 0.755 | 0.726 | 0.47 | 0.298861 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.002 | 0.193 | 1.72794 / 37.7 | element 1 |
| 2 | -25.544 | 0.006 | air |  |
| 3 | 2.475 | 0.119 | 1.80811 / 46.3 | element 2 |
| 4 | 1.21 | 0.395 | air |  |
| 5 | 13.52 | 0.091 | 1.80811 / 46.3 | element 3 |
| 6 | 3.628 | 0.006 | air |  |
| 7 | 1.578 | 0.256 | 1.70442 / 29.9 | element 4 |
| 8 | 5.321 | 0.381 | air |  |
| 9 | -1.578 | 0.087 | 1.83932 / 36.9 | element 5 |
| 10 | -3.772 | 0.006 | air |  |
| 11 | -75.588 | 0.429 | 1.51825 / 63.9 | element 6 |
| 12 | -1.012 | 0.094 | 1.81078 / 40.7 | element 7 |
| 13 | -1.371 | 0.031 | air |  |
| 14 | 3.881 | 0.203 | 1.51872 / 64 | element 8 |
| 15 | -3.881 | 0.046 | air |  |
| 16 | 6.608 | 0.062 | 1.51872 / 64 | element 9 |
| 17 | 0.96 | 0.256 | air |  |
| 18 | -1.249 | 0.053 | 1.51872 / 64 | element 10 |
| 19 | 1.538 | d19 | air |  |
| 20 | infinity | 0.138 | 1.77621 / 49.3 | element 11 |
| 21 | -1.791 | 0.006 | air |  |
| 22 | 1.514 | 0.103 | 1.70557 / 41 | element 12 |
| 23 | 2.633 | d23 | air |  |
| 24 | 3.952 | 0.041 | 1.69417 / 30.8 | element 13 |
| 25 | 0.928 | 0.127 | 1.77621 / 49.3 | element 14 |
| 26 | -3.463 | d26 | air |  |
| 27 | 1.295 | 0.044 | 1.81264 / 25.2 | element 15 |
| 28 | 0.863 | d28 | air |  |
| 29 | -0.535 | 0.059 | 1.85504 / 23.6 | element 16 |
| 30 | -1.359 | 0.197 | 1.71615 / 53.6 | element 17 |
| 31 | -0.705 | 0.006 | air |  |
| 32 | 9.248 | 0.177 | 1.71615 / 53.6 | element 18 |
| 33 | -1.753 | 0.314 | air |  |
| 34 | 2.803 | 0.132 | 1.81264 / 25.2 | element 19 |
| 35 | -22.951 | 0 | air |  |
| 36 | infinity | 0.719 | 1.51825 / 63.8 |  |
| 37 | infinity | 0.084 | air |  |
| 38 | infinity | 0.094 | 1.51825 / 63.8 |  |
| 39 | infinity | d39 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.8 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 1.1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the diaphragm is between the twelfth and the thirteenth element. It does
  not say where.
- The patent prints the lens from the screen side: the object is the screen.
