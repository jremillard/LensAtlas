# Zoom lens, 10 elements, 8.05 to 31.31 mm

- lens: US7580201B2/embodiment-1
- source: US7580201B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.05 to 31.31
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asia Optical Co., Inc from the patent "Zoom lens system". It has 10 elements and 4
aspheric surfaces. The focal length is 8.05 to 31.31 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d10 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8.05 | not given | not given | 0.2 | 17.08313 | 4.388175 | 4.437559 | 5.062106 |
| 2 | 16.07 | not given | not given | 10.217877 | 7.007802 | 1.286246 | 8 | 5.728033 |
| 3 | 31.31 | not given | not given | 19.334206 | 0.799915 | 0.8 | 15 | 4.127322 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.4979 | 5.974 | 1.4875 / 70.23 | element 1 |
| 2 | -103.4744 | 0.711 | air |  |
| 3 | -67.8529 | 1.8 | 1.8466 / 23.78 | element 2 |
| 4 | -91.0189 | d4 | air |  |
| 5 | -329.6936 | 2.5 | 1.5855 / 29.9 | element 3, asphere |
| 6 | 8.4989 | 5.896 | air | asphere |
| 7 | -17.8119 | 2.4 | 1.4875 / 70.23 | element 4 |
| 8 | 17.4042 | 3.881 | 1.8052 / 25.43 | element 5 |
| 9 | -90.9936 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 11.7565 | 0.08 | 1.52 / 52 | element 6, asphere |
| 12 | 10.9628 | 5.3 | 1.5688 / 56.36 | element 7 |
| 13 | -22.75 | 0.1 | air |  |
| 14 | 11.7696 | 3.983 | 1.7432 / 49.3 | element 8 |
| 15 | -60.5215 | 0.762 | 1.8466 / 23.8 | element 9 |
| 16 | 6.6212 | d16 | air |  |
| 17 | 9.7707 | 3 | 1.5247 / 56.2 | element 10, asphere |
| 18 | 84.9241 | 0 | air |  |
| 19 | infinity | 2 | 1.51633 / 64.1 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 6.4974E-05 | -2.8539E-07 | 0 | 0 |
| 6 | 0 | 2.9736E-05 | 6.1087E-07 | 0 | 0 |
| 11 | 0.001707 | -1.51E-04 | 6.6001E-07 | -3.3193E-08 | 5.1675E-10 |
| 17 | 0 | -7.6936E-05 | 6.5992E-07 | -1.0868E-08 | 2.7339E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.05 | mm | 0.0322 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 16.07 | mm | 0.0643 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 31.31 | mm | 0.125 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
