# Zoom lens, 6 elements, 8.01 to 22.42 mm, f/3.6 to 5.74

- lens: US7061688B2/embodiment-3
- source: US7061688B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 8.01 to 22.42
- f_number: 3.6 to 5.74
- half_field_deg: 32.3 to 12.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Zoom lens with a vibration-proof function". It
has 6 elements and 4 aspheric surfaces. The focal length is 8.01 to 22.42 mm at f/3.6 to 5.74, with
a half field of 32.3 to 12.1 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 | d15 |
|---|---|---|---|---|---|---|
| 1 | 8.01 | 3.6 | 32.3 | 21.32 | 13.87 | -0.00372 |
| 2 | 22.42 | 5.74 | 12.1 | 3.2 | 29.83 | -0.020787 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.331 | 1.2 | 1.8061 / 40.7 | element 1, asphere |
| 2 | 5.716 | 3.75 | air | asphere |
| 3 | 11.497 | 2.2 | 1.92285 / 20.9 | element 2 |
| 4 | 18.944 | d4 | air |  |
| 5 | infinity | 0.6 | air | stop |
| 6 | 6.506 | 2.86 | 1.5168 / 64.2 | element 3 |
| 7 | -80.182 | 2.48 | air |  |
| 8 | -12.075 | 1 | 1.80517 / 25.4 | element 4 |
| 9 | 10.898 | 0.2 | air |  |
| 10 | 7.768 | 3.4 | 1.72249 / 29.2 | element 5, asphere |
| 11 | 46.635 | 0.5 | air | asphere |
| 12 | 26.831 | 3.4 | 1.51823 / 58.9 | element 6 |
| 13 | -24.552 | d13 | air |  |
| 14 | infinity | 1.1 | 1.5168 / 64.2 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.02474 | -8.64877E-05 | -1.89488E-07 | 1.26071E-08 | -7.45148E-11 |
| 2 | -0.65411 | -4.78927E-05 | -3.45835E-06 | 3.87776E-08 | -1.08779E-11 |
| 10 | -1.17029 | 2.24115E-07 | -1.80341E-06 | -7.38519E-07 | -3.09217E-09 |
| 11 | -1.55133 | 6.45269E-04 | 7.99282E-06 | -6.32758E-07 | -5.58905E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.01 | mm | 0.032 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 22.42 | mm | 0.0897 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
