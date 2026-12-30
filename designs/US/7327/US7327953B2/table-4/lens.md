# Zoom lens, 11 elements, 6.83 to 19.54 mm, f/3.6 to 4.25

- lens: US7327953B2/table-4
- source: US7327953B2
- example: Table 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.83 to 19.54
- f_number: 3.6 to 4.25
- half_field_deg: 30.24 to 10.72
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging device". It has 11 elements
and 6 aspheric surfaces. The focal length is 6.83 to 19.54 mm at f/3.6 to 4.25, with a half field of
30.24 to 10.72 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d17 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.83 | 3.6 | 30.24 | 0.6 | 6.549 | 6.676 | 1.632 | 0.99583 |
| 2 | 11.68 | 3.81 | 17.8 | 4.166 | 2.982 | 4.289 | 4.019 | 0.99192 |
| 3 | 19.54 | 4.25 | 10.72 | 6.649 | 0.5 | 2.016 | 6.291 | 0.95411 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.824 | 0.8 | 1.92286 / 20.884 | element 1 |
| 2 | 10.610 | 1.692 | air |  |
| 3 | infinity | 10.04 | 1.83500 / 42.984 | prism, filter or cover glass |
| 4 | infinity | 0.3 | air |  |
| 5 | 12.806 | 2.247 | 1.69350 / 53.201 | element 2, asphere |
| 6 | -22.355 | d6 | air | asphere |
| 7 | 160.098 | 0.5 | 1.83500 / 42.984 | element 3 |
| 8 | 7.112 | 0.863 | air |  |
| 9 | -10.046 | 0.45 | 1.83500 / 42.984 | element 4 |
| 10 | 8.690 | 1.123 | 1.92286 / 20.884 | element 5 |
| 11 | 167.317 | d11 | air |  |
| 12 | 10.470 | 1.468 | 1.69350 / 53.201 | element 6, asphere |
| 13 | -20.925 | 1 | air | asphere |
| 14 | infinity | d14 | air | stop |
| 15 | 10.551 | 1.778 | 1.58313 / 59.460 | element 7, asphere |
| 16 | -8.678 | 0.5 | 1.84666 / 23.785 | element 8 |
| 17 | -15.262 | d17 | air |  |
| 18 | 290.056 | 0.5 | 1.84666 / 23.785 | element 9 |
| 19 | 4.274 | 1.616 | 1.48749 / 70.441 | element 10 |
| 20 | 12.116 | 3.3 | air |  |
| 21 | 9.938 | 1.5 | 1.82121 / 24.060 | element 11, asphere |
| 22 | 42.003 | 2.25 | air |  |
| 23 | infinity | 1 | 1.51680 / 64.198 | prism, filter or cover glass |
| 24 | infinity | 1.12 | air |  |
| 25 | infinity | 0.5 | 1.51680 / 64.198 | prism, filter or cover glass |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -5.68516E-05 | 3.06406E-06 | -2.04971E-07 | 2.88123E-09 |
| 6 | 0 | 3.44007E-05 | 3.18929E-06 | -2.44248E-07 | 4.3025E-09 |
| 12 | 0 | -2.21211E-05 | 2.03278E-05 | -1.41299E-06 | 2.05676E-07 |
| 13 | 0 | 2.58952E-04 | 2.79247E-05 | -2.37181E-06 | 2.70745E-07 |
| 15 | 0 | -2.29359E-04 | 6.4537E-06 | -1.22235E-06 | 6.20922E-08 |
| 21 | 0 | -5.46399E-05 | 1.23335E-06 | 2.68354E-07 | -7.37017E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.83 | mm | 0.0273 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 11.68 | mm | 0.0467 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 19.54 | mm | 0.0782 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The table prints 5 for the last distance. The rays do not meet there at every position, so the
  paraxial focus is used here. The printed distance may be one of a cover glass, of one position
  only or of another focus setting.
