# Zoom lens, 12 elements, 7.526 to 59.17 mm, f/2

- lens: US5719708A/embodiment-6
- source: US5719708A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.526 to 59.17
- f_number: 2
- half_field_deg: 29.8 to 3.75
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 12 elements and
3 aspheric surfaces. The focal length is 7.526 to 59.17 mm at f/2, with a half field of 29.8 to 3.75
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 7.526 | 2 | 29.8 | 2 | 35.6544 | 9.2255 | 11.637723 |
| 2 | 21.129 | 2 | 10.5 | 21.054 | 16.3279 | 6.723 | 14.410618 |
| 3 | 59.173 | 2 | 3.75 | 34.1201 | 2 | 9.5306 | 12.866513 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.946 | 1.8 | 1.81265 / 25.43 | element 1 |
| 2 | 40.2088 | 6.2 | 1.57098 / 71.3 | element 2 |
| 3 | -379.9415 | 0.1 | air |  |
| 4 | 36.8445 | 4.5 | 1.49845 / 81.61 | element 3 |
| 5 | 100.79 | d5 | air |  |
| 6 | -114.4474 | 1 | 1.65425 / 58.52 | element 4 |
| 7 | 9.7882 | 4.5 | air | asphere |
| 8 | -17.8771 | 1 | 1.62032 / 63.39 | element 5 |
| 9 | 685.7622 | 0.2 | air |  |
| 10 | 30.7715 | 2.2008 | 1.81265 / 25.43 | element 6 |
| 11 | -186.6553 | d11 | air |  |
| 12 | infinity | 1.1 | air | stop |
| 13 | 14.6941 | 4.1362 | 1.6052 / 65.48 | element 7, asphere |
| 14 | -58.0487 | 0.8 | 1.64419 / 34.48 | element 8 |
| 15 | 45.116 | d15 | air |  |
| 16 | 32.1294 | 2.6459 | 1.69979 / 55.53 | element 9, asphere |
| 17 | 725.1398 | 0.1 | air |  |
| 18 | 20.6521 | 1 | 1.74706 / 27.79 | element 10 |
| 19 | 10.5018 | 4.4745 | 1.62032 / 63.39 | element 11 |
| 20 | -34.9547 | 0.1 | air |  |
| 21 | 17.9454 | 1.6976 | 1.61686 / 37 | element 12 |
| 22 | 9.4582 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | -3.7821E-05 | -4.4922E-07 | -3.8608E-09 |
| 13 | 0 | -2.9497E-05 | -1.0035E-07 | 2.5707E-10 |
| 16 | 0 | -7.0324E-05 | -4.1355E-08 | -4.7526E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.526 | mm | 0.0301 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 21.129 | mm | 0.0845 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 59.173 | mm | 0.3 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text of the patent prints the exponent of A8 at surface 7 without its minus sign, a fault of
  the text. It is read as negative.
- The patent also prints a last space D3' for each position, for an object at a finite distance. The
  spaces here are for an object at infinity.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
