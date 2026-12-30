# Zoom projection lens, 12 elements, 1 to 1.37 mm, f/2.7 to 3.3

- lens: US6493152B2/embodiment-1-lens-table-3
- source: US6493152B2
- example: Embodiment 1 lens table 3, in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 1.37
- f_number: 2.7 to 3.3
- half_field_deg: 22 to 16.3
- wavelength_um: 0.5461
- reading: program

## Description

A zoom projection lens by Fuji Photo Optical Co., Ltd. from the patent "Wide converter lens". It has
12 elements with spherical surfaces only. The focal length is 1 to 1.37 mm at f/2.7 to 3.3, with a
half field of 22 to 16.3 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 11. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 | d13 | d15 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.7 | 22 | 0.491 | 1.14 | 0.292 | 0.277 | 0.305757 |
| 2 | 1.37 | 3.3 | 16.3 | 0.249 | 0.755 | 0.726 | 0.47 | 0.298857 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.881 | 0.203 | 1.51872 / 64 | element 1 |
| 2 | -3.881 | 0.046 | air |  |
| 3 | 6.608 | 0.062 | 1.51872 / 64 | element 2 |
| 4 | 0.96 | 0.256 | air |  |
| 5 | -1.249 | 0.053 | 1.51872 / 64 | element 3 |
| 6 | 1.538 | d6 | air |  |
| 7 | infinity | 0.138 | 1.77621 / 49.3 | element 4 |
| 8 | -1.791 | 0.006 | air |  |
| 9 | 1.514 | 0.103 | 1.70557 / 41 | element 5 |
| 10 | 2.633 | d10 | air |  |
| 11 | 3.952 | 0.041 | 1.69417 / 30.8 | element 6 |
| 12 | 0.928 | 0.127 | 1.77621 / 49.3 | element 7 |
| 13 | -3.463 | d13 | air |  |
| 14 | 1.295 | 0.044 | 1.81264 / 25.2 | element 8 |
| 15 | 0.863 | d15 | air |  |
| 16 | -0.535 | 0.059 | 1.85504 / 23.6 | element 9 |
| 17 | -1.359 | 0.197 | 1.71615 / 53.6 | element 10 |
| 18 | -0.705 | 0.006 | air |  |
| 19 | 9.248 | 0.177 | 1.71615 / 53.6 | element 11 |
| 20 | -1.753 | 0.314 | air |  |
| 21 | 2.803 | 0.132 | 1.81264 / 25.2 | element 12 |
| 22 | -22.951 | 0 | air |  |
| 23 | infinity | 0.719 | 1.51825 / 63.8 |  |
| 24 | infinity | 0.084 | air |  |
| 25 | infinity | 0.094 | 1.51825 / 63.8 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| f_2 | focal length | position 2 | 1.37 | mm | 0.006 | printed | lens table of Embodiment 1 lens table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the diaphragm is between the fifth and the sixth element of the
  projection lens (numbers 12 and 13 with the converter). It does not say where.
- The patent prints the lens from the screen side: the object is the screen.
