# Zoom lens, 10 elements, 7.99 to 58.97 mm, f/2.9 to 3.11

- lens: US6741399B2/table-1
- source: US6741399B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.99 to 58.97
- f_number: 2.9 to 3.11
- half_field_deg: 29.1 to 4.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Four-group zoom lens". It has 10
elements and 3 aspheric surfaces. The focal length is 7.99 to 58.97 mm at f/2.9 to 3.11, with a half
field of 29.1 to 4.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.99 | 2.9 | 29.1 | 1 | 26.649 | 9.713 | 18.074 | 0.001211 |
| 2 | 21.73 | not given | not given | 14.842 | 12.807 | 5.181 | 22.606 | 0.000506 |
| 3 | 58.97 | 3.11 | 4.3 | 24.86 | 2.788 | 5.804 | 21.982 | 0.002901 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.1612 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | 33.181 | 5.87 | 1.48749 / 70.2 | element 2 |
| 3 | -305.0649 | 0.1 | air |  |
| 4 | 32.6423 | 4.16 | 1.713 / 53.9 | element 3 |
| 5 | 145.0819 | d5 | air |  |
| 6 | -2531.09 | 0.91 | 1.883 / 40.8 | element 4 |
| 7 | 9.6159 | 4.32925 | air |  |
| 8 | -24.5502 | 0.81 | 1.51823 / 58.9 | element 5 |
| 9 | 11.221 | 2.84 | 1.84666 / 23.8 | element 6 |
| 10 | 54.4711 | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 19.4008 | 1.8 | 1.50869 / 56 | element 7, asphere |
| 13 | infinity | d13 | air | asphere |
| 14 | 13.6465 | 1.8 | 1.84666 / 23.8 | element 8 |
| 15 | 7.79 | 3.75 | 1.48749 / 70.4 | element 9 |
| 16 | -29.1202 | 2.49829 | air |  |
| 17 | -6.9234 | 1.66 | 1.50869 / 56 | element 10 |
| 18 | -6.5822 | d18 | air | asphere |
| 19 | infinity | 1.05 | 1.5168 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -0.1964840852 | -1.320198156E-05 | -6.449070872E-06 | 2.128593676E-07 | -4.134684466E-09 |
| 13 | 0 | 1.545664698E-05 | -7.272509553E-06 | 2.497520223E-07 | -4.531561882E-09 |
| 18 | -1.3184336782 | -4.201494996E-04 | -2.214633189E-06 | -7.30155336E-08 | -7.908777967E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.99 | mm | 0.032 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 21.73 | mm | 0.0869 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 58.97 | mm | 0.236 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
