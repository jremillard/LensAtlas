# Zoom projection lens, 19 elements, 1.3 to 1.56 mm, f/2 to 2.3

- lens: US6449100B2/table-1
- source: US6449100B2
- example: Table 1, in text.md
- type: zoom projection lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1.3 to 1.56
- f_number: 2 to 2.3
- half_field_deg: 18.5 to 15.3
- wavelength_um: 0.5461
- reading: program

## Description

A zoom projection lens by Fuji Photo Optical Co., Ltd. from the patent "Teleconverter lens". It has
19 elements with spherical surfaces only. The focal length is 1.3 to 1.56 mm at f/2 to 2.3, with a
half field of 18.5 to 15.3 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d17 | d21 | d24 | d26 | d35 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.3 | 2 | 18.5 | 0.181 | 0.566 | 0.397 | 0.26 | 0.212187 |
| 2 | 1.56 | 2.3 | 15.3 | 0.05 | 0.335 | 0.577 | 0.442 | 0.212389 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.073 | 0.521 | 1.63003 / 35.4 | element 1 |
| 2 | 14.158 | 0.111 | 1.6734 / 47 | element 2 |
| 3 | 2.933 | 0.006 | air |  |
| 4 | 1.461 | 0.417 | 1.51825 / 63.9 | element 3 |
| 5 | 4.337 | 0.111 | 1.85501 / 23.7 | element 4 |
| 6 | 1.22 | 0.58 | air |  |
| 7 | 38.305 | 0.287 | 1.63003 / 25.4 | element 5 |
| 8 | -1.258 | 0.084 | 1.62287 / 60.1 | element 6 |
| 9 | -19.669 | 0.111 | air |  |
| 10 | infinity | 0.095 | 1.71615 / 53.7 | element 7 |
| 11 | -3.011 | 0.006 | air |  |
| 12 | 4.063 | 0.046 | 1.48914 / 70.2 | element 8 |
| 13 | 0.77 | 0.215 | air |  |
| 14 | -1.096 | 0.04 | 1.8393 / 37.1 | element 9 |
| 15 | 1.705 | 0.115 | air |  |
| 16 | 3.396 | 0.12 | 1.81263 / 25.3 | element 10 |
| 17 | -3.396 | d17 | air |  |
| 18 | -25.142 | 0.104 | 1.71615 / 53.7 | element 11 |
| 19 | -1.885 | 0.006 | air |  |
| 20 | 2.414 | 0.099 | 1.80831 / 46.3 | element 12 |
| 21 | -8.685 | d21 | air |  |
| 22 | 2.756 | 0.14 | 1.77621 / 49.4 | element 13 |
| 23 | -0.985 | 0.04 | 1.7231 / 29.3 | element 14 |
| 24 | -12.321 | d24 | air |  |
| 25 | 1.114 | 0.039 | 1.85504 / 23.6 | element 15 |
| 26 | 0.745 | d26 | air |  |
| 27 | -0.567 | 0.046 | 1.85504 / 23.6 | element 16 |
| 28 | infinity | 0.22 | 1.48914 / 70.2 | element 17 |
| 29 | -0.705 | 0.006 | air |  |
| 30 | infinity | 0.186 | 1.77621 / 49.4 | element 18 |
| 31 | -1.232 | 0.022 | air |  |
| 32 | 1.996 | 0.178 | 1.85504 / 23.6 | element 19 |
| 33 | -17.052 | 0.168 | air |  |
| 34 | infinity | 0.87 | 1.51825 / 63.9 |  |
| 35 | infinity | d35 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.3 | mm | 0.051 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 1.56 | mm | 0.00624 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the lens from the screen side: the object is the screen.
