# Zoom lens, 13 elements, 8.499 to 50.996 mm, f/2

- lens: US5719708A/embodiment-8
- source: US5719708A
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.499 to 50.996
- f_number: 2
- half_field_deg: 26.35 to 4.35
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 13 elements and
2 aspheric surfaces. The focal length is 8.499 to 50.996 mm at f/2, with a half field of 26.35 to
4.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 8.499 | 2 | 26.35 | 2 | 24.297 | 8.0125 | 10.078508 |
| 2 | 19.996 | 2 | 11.2 | 11.7826 | 6.0932 | 3.9138 | 14.93846 |
| 3 | 50.996 | 2 | 4.35 | 34.2599 | 2 | 6.7193 | 9.850725 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.6553 | 1.6 | 1.81265 / 25.43 | element 1 |
| 2 | 41.07 | 7 | 1.57098 / 71.3 | element 2 |
| 3 | -1277.3716 | 0.1 | air |  |
| 4 | 36.5344 | 4.5 | 1.49845 / 81.61 | element 3 |
| 5 | 125.193 | d5 | air |  |
| 6 | -793.4739 | 1 | 1.64254 / 60.09 | element 4 |
| 7 | 10.4763 | 3.802 | air |  |
| 8 | -22.3664 | 1 | 1.62032 / 63.39 | element 5 |
| 9 | 42.0247 | 0.2 | air |  |
| 10 | 21.8558 | 2 | 1.85501 / 23.88 | element 6 |
| 11 | 97.0316 | d11 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | 14.0128 | 3.3405 | 1.65425 / 58.52 | element 7, asphere |
| 14 | -44.3413 | 0.8 | 1.64419 / 34.48 | element 8 |
| 15 | 38.3026 | d15 | air |  |
| 16 | 48.4359 | 2 | 1.69979 / 55.53 | element 9, asphere |
| 17 | 48235.7467 | 0.1 | air |  |
| 18 | 23.3756 | 1 | 1.74706 / 27.79 | element 10 |
| 19 | 10.6871 | 4.8 | 1.62032 / 63.39 | element 11 |
| 20 | -24.8252 | 0.1 | air |  |
| 21 | 69.4731 | 2.0524 | 1.69979 / 55.53 | element 12 |
| 22 | -66.3076 | 0.1 | air |  |
| 23 | 20.302 | 1.4 | 1.60718 / 38.01 | element 13 |
| 24 | 8.6006 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | -3.5835E-05 | -1.271E-07 | -7.9115E-10 |
| 16 | 0 | -1.2087E-04 | -5.2495E-08 | -3.1805E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.499 | mm | 0.034 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 19.996 | mm | 0.08 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 50.996 | mm | 0.204 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- A8 of surface 13 is printed as -7.9115 x 10^9; the minus sign of the power was lost.
- The space after surface 15 is printed twice, for a far and for a near object. The table has the
  one for the far object, with which the printed focal lengths follow.
