# Zoom lens, 8 elements, 36.22 to 68.38 mm, f/3.6 to 4.6

- lens: US4726666A/embodiment-1
- source: US4726666A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.22 to 68.38
- f_number: 3.6 to 4.6
- half_field_deg: 31.5 to 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konishiroku Photo Industry Co., Ltd. from the patent "Two-group zoom lens". It has 8
elements and 2 aspheric surfaces. The focal length is 36.22 to 68.38 mm at f/3.6 to 4.6, with a half
field of 31.5 to 17.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d16 |
|---|---|---|---|---|---|
| 1 | 36.22 | 3.6 | 31.5 | 31.43 | 38.561048 |
| 2 | 50.52 | not given | not given | 13 | 46.956261 |
| 3 | 68.38 | 4.6 | 17.5 | 0.8 | 57.44247 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106.815 | 1.4 | 1.72342 / 38 | element 1 |
| 2 | 25.457 | 3.8 | air |  |
| 3 | 77.143 | 1.4 | 1.8061 / 40.9 | element 2 |
| 4 | 37.32 | 3.84 | air |  |
| 5 | 32.607 | 3.35 | 1.80518 / 25.4 | element 3 |
| 6 | 81.207 | d6 | air |  |
| 7 | 17.614 | 4.4 | 1.60311 / 58.2 | element 4 |
| 8 | 340.552 | 2.6 | air |  |
| 9 | 16.306 | 2.15 | 1.60311 / 64.1 | element 5 |
| 10 | 27.182 | 1.26 | air |  |
| 11 | infinity | 2.61 | 1.80518 / 25.4 | element 6 |
| 12 | 13.395 | 1.81 | air |  |
| 13 | 18.812 | 2.2 | 1.72825 / 28.5 | element 7 |
| 14 | 79.989 | 2.32 | air |  |
| 15 | -39.999 | 1.5 | 1.492 / 55 | element 8, asphere |
| 16 | -46.261 | d16 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 15 | 11.913 | -5.34554E-06 | 1.29474E-07 | 4.79449E-09 | -2.38673E-11 | -1.51968E-12 |
| 16 | -10.3895 | 1.45718E-05 | 2.65472E-07 | -2.35655E-09 | 2.41081E-10 | -3.72472E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.22 | mm | 0.145 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.61 | mm | 0.154 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 50.52 | mm | 0.202 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 68.38 | mm | 0.274 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 47.03 | mm | 0.188 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 57.55 | mm | 0.23 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
