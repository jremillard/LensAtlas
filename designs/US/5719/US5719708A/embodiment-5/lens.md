# Zoom lens, 13 elements, 9 to 71.38 mm, f/2.8

- lens: US5719708A/embodiment-5
- source: US5719708A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9 to 71.38
- f_number: 2.8
- half_field_deg: 25.28 to 3.1
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 13 elements and
2 aspheric surfaces. The focal length is 9 to 71.38 mm at f/2.8, with a half field of 25.28 to 3.1
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 9 | 2.8 | 25.28 | 1.5 | 30.1516 | 8.1486 | 12.239694 |
| 2 | 25.585 | 2.8 | 8.75 | 17.7038 | 13.9482 | 4.3038 | 16.070076 |
| 3 | 71.379 | 2.8 | 3.1 | 30.1528 | 1.5 | 8.3022 | 12.095163 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.8796 | 1.8 | 1.81265 / 25.43 | element 1 |
| 2 | 37.0499 | 5.3 | 1.62032 / 63.39 | element 2 |
| 3 | -300.9125 | 0.1 | air |  |
| 4 | 34.1165 | 3.8 | 1.43985 / 94.97 | element 3 |
| 5 | 114.5311 | d5 | air |  |
| 6 | 183.0792 | 1 | 1.65425 / 58.52 | element 4 |
| 7 | 15.2854 | 3.52 | air |  |
| 8 | -50.4779 | 1 | 1.64254 / 60.09 | element 5 |
| 9 | 14.8228 | 0.2 | air |  |
| 10 | 15.3225 | 2.2 | 1.81265 / 25.43 | element 6 |
| 11 | 136.8865 | 2.5 | air |  |
| 12 | -21.5253 | 1.1 | 1.64254 / 60.09 | element 7 |
| 13 | -270.0894 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 14.5161 | 1.8 | 1.62032 / 63.39 | element 8, asphere |
| 16 | 30.8071 | 0.1 | air |  |
| 17 | 10.7729 | 2.1468 | 1.62032 / 63.39 | element 9 |
| 18 | -81.8844 | 0.739 | air |  |
| 19 | 127.6552 | 0.8 | 1.67158 / 33.04 | element 10 |
| 20 | 9.121 | d20 | air |  |
| 21 | 15.1686 | 1 | 1.67766 / 32.1 | element 11, asphere |
| 22 | 10.353 | 3.7253 | 1.62032 / 63.39 | element 12 |
| 23 | -55.1143 | 0.1 | air |  |
| 24 | 10.2309 | 1.67 | 1.63004 / 35.7 | element 13 |
| 25 | 7.78 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | 0 | -7.3535E-05 | -3.7092E-07 | -1.5315E-09 |
| 21 | 0 | -6.6331E-05 | -2.6794E-07 | -2.6836E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 25.585 | mm | 0.13 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 71.379 | mm | 0.36 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The text of the patent prints the exponent of A8 at surface 15 without its minus sign, a fault of
  the text. It is read as negative.
- The patent also prints a last space D3' for each position, for an object at a finite distance. The
  spaces here are for an object at infinity.
