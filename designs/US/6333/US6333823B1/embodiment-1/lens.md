# Zoom lens, 9 elements, 8.5 to 24 mm, f/2.8 to 4.9

- lens: US6333823B1/embodiment-1
- source: US6333823B1
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.5 to 24
- f_number: 2.8 to 4.9
- half_field_deg: 28.7 to 10.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 9
elements and 2 aspheric surfaces. The focal length is 8.5 to 24 mm at f/2.8 to 4.9, with a half
field of 28.7 to 10.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 | d9 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8.5 | 2.8 | 28.7 | 1.8 | 22.48 | 10.092 | 10.657 | 0.000508 |
| 2 | 23.1 | 4.7 | 10.9 | 12.386 | 11.894 | 1.52 | 19.228 | 0.000716 |
| 3 | 24 | 4.9 | 10.5 | 12.359 | 11.921 | 0.877 | 19.871 | 0.001218 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.665 | 4.839 | 1.48749 / 70.2 | element 1 |
| 2 | 970.454 | d2 | air |  |
| 3 | 23.841 | 1.4 | 1.757 / 47.8 | element 2, asphere |
| 4 | 7.468 | 4.317 | air |  |
| 5 | 211.903 | 1.3 | 1.816 / 46.6 | element 3 |
| 6 | 22.881 | 0.1 | air |  |
| 7 | 10.596 | 3 | 1.84666 / 23.8 | element 4 |
| 8 | 14.926 | d8 | air |  |
| 9 | infinity | d9 | air | stop in the patent, stop |
| 10 | 9.846 | 3.011 | 1.58913 / 61.2 | 9 in the patent, element 5, asphere |
| 11 | -38.122 | 0.1 | air | 10 in the patent |
| 12 | 20.062 | 3 | 1.48749 / 70.2 | 11 in the patent, element 6 |
| 13 | -14.152 | 1.2 | 1.84666 / 23.8 | 12 in the patent, element 7 |
| 14 | -30.286 | 0.985 | air | 13 in the patent |
| 15 | -131.386 | 1.3 | 1.801 / 35 | 14 in the patent, element 8 |
| 16 | 7.489 | 1.515 | air | 15 in the patent |
| 17 | 16.478 | 2.114 | 1.7552 / 27.5 | 16 in the patent, element 9 |
| 18 | -137.956 | d18 | air | 17 in the patent |
| 19 | infinity | 3.79 | 1.51633 / 64.1 | 18 in the patent |
| 20 | infinity | d20 | air | 19 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -4.359E-06 | 6.936E-08 | 0 |
| 10 | 0 | -1.306E-04 | -1.115E-07 | -1.907E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.5 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 23.1 | mm | 0.0924 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 24 | mm | 0.096 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
