# Zoom lens, 12 elements, 29 to 101.28 mm, f/3.6 to 4.7

- lens: US6487023B2/embodiment-1
- source: US6487023B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 101.28
- f_number: 3.6 to 4.7
- half_field_deg: 38 to 11.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system and a zoom lens
barrel therefor". It has 12 elements and one aspheric surface. The focal length is 29 to 101.28 mm
at f/3.6 to 4.7, with a half field of 38 to 11.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 29 | 3.6 | 38 | 2.4 | 10.97 | 7.14 | 38.013271 |
| 2 | 50 | 4.2 | 23 | 14.05 | 5.98 | 3.72 | 50.065703 |
| 3 | 101.28 | 4.7 | 11.7 | 30.19 | 1.19 | 1.47 | 62.090667 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 185.763 | 1.8 | 1.84666 / 23.8 | element 1 |
| 2 | 74.251 | 6.16 | 1.60311 / 60.7 | element 2 |
| 3 | -392.483 | 0.1 | air |  |
| 4 | 39.284 | 5.15 | 1.6968 / 55.5 | element 3 |
| 5 | 82.396 | d5 | air |  |
| 6 | 79.187 | 1.5 | 1.83481 / 42.7 | element 4 |
| 7 | 13.39 | 5.01 | air |  |
| 8 | -27.945 | 1.3 | 1.804 / 46.6 | element 5 |
| 9 | 112.643 | 0.1 | air |  |
| 10 | 30.166 | 4.53 | 1.78472 / 25.7 | element 6 |
| 11 | -24.553 | 0.28 | air |  |
| 12 | -21.754 | 1.3 | 1.804 / 46.6 | element 7 |
| 13 | 400.451 | d13 | air |  |
| 14 | infinity | 1 | air | stop in the patent, stop |
| 15 | 46.313 | 3.43 | 1.51633 / 64.1 | 14 in the patent, element 8 |
| 16 | -46.313 | 0.1 | air | 15 in the patent |
| 17 | 26.648 | 3.74 | 1.6228 / 57 | 16 in the patent, element 9 |
| 18 | -97.031 | 0.85 | air | 17 in the patent |
| 19 | -34.986 | 1.5 | 1.84666 / 23.8 | 18 in the patent, element 10 |
| 20 | 623.265 | d20 | air | 19 in the patent |
| 21 | 31.823 | 4.4 | 1.48749 / 70.2 | 20 in the patent, element 11 |
| 22 | -31.823 | 5.68 | air | 21 in the patent |
| 23 | -1000 | 2 | 1.6393 / 44.9 | 22 in the patent, element 12, asphere |
| 24 | 42.561 | d24 | air | 23 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 23 | -1 | -4.869E-05 | -9.213E-08 | -2.98E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38 | mm | 0.152 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 50.03 | mm | 0.2 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 101.28 | mm | 0.405 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 62.08 | mm | 0.248 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
