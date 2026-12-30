# Zoom projection lens, 13 elements, 1 to 1.2 mm, f/2 to 2.3

- lens: US6449100B2/table-3
- source: US6449100B2
- example: Table 3, in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 1.2
- f_number: 2 to 2.3
- half_field_deg: 23.6 to 19.7
- wavelength_um: 0.5461
- reading: program

## Description

A zoom projection lens by Fuji Photo Optical Co., Ltd. from the patent "Teleconverter lens". It has
13 elements with spherical surfaces only. The focal length is 1 to 1.2 mm at f/2 to 2.3. The table
gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d12 | d15 | d17 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2 | 23.6 | 0.181 | 0.566 | 0.397 | 0.26 | 0.212098 |
| 2 | 1.2 | 2.3 | 19.7 | 0.05 | 0.335 | 0.577 | 0.442 | 0.212261 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.095 | 1.71615 / 53.7 | element 1 |
| 2 | -3.011 | 0.006 | air |  |
| 3 | 4.063 | 0.046 | 1.48914 / 70.2 | element 2 |
| 4 | 0.77 | 0.215 | air |  |
| 5 | -1.096 | 0.04 | 1.8393 / 37.1 | element 3 |
| 6 | 1.705 | 0.115 | air |  |
| 7 | 3.396 | 0.12 | 1.81263 / 25.3 | element 4 |
| 8 | -3.396 | d8 | air |  |
| 9 | -25.142 | 0.104 | 1.71615 / 53.7 | element 5 |
| 10 | -1.885 | 0.006 | air |  |
| 11 | 2.414 | 0.099 | 1.80831 / 46.3 | element 6 |
| 12 | -8.685 | d12 | air |  |
| 13 | 2.756 | 0.14 | 1.77621 / 49.4 | element 7 |
| 14 | -0.985 | 0.04 | 1.7231 / 29.3 | element 8 |
| 15 | -12.321 | d15 | air |  |
| 16 | 1.114 | 0.039 | 1.85504 / 23.6 | element 9 |
| 17 | 0.745 | d17 | air |  |
| 18 | -0.567 | 0.046 | 1.85504 / 23.6 | element 10 |
| 19 | infinity | 0.22 | 1.48914 / 70.2 | element 11 |
| 20 | -0.705 | 0.006 | air |  |
| 21 | infinity | 0.186 | 1.77621 / 49.4 | element 12 |
| 22 | -1.232 | 0.022 | air |  |
| 23 | 1.996 | 0.178 | 1.85504 / 23.6 | element 13 |
| 24 | -17.052 | 0.168 | air |  |
| 25 | infinity | 0.87 | 1.51825 / 63.9 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Table 3 in text.md |
| f_2 | focal length | position 2 | 1.2 | mm | 0.051 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the lens from the screen side: the object is the screen.
