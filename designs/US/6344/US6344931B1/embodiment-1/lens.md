# Zoom lens, 8 elements, 8.5 to 25 mm, f/2.6 to 4

- lens: US6344931B1/embodiment-1
- source: US6344931B1
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.5 to 25
- f_number: 2.6 to 4
- half_field_deg: 34.4 to 12.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 8
elements and one aspheric surface. The focal length is 8.5 to 25 mm at f/2.6 to 4, with a half field
of 34.4 to 12.4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d8 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 8.5 | 2.6 | 34.4 | 2 | 22.51 | 4.94 | -0.011629 |
| 2 | 14.5 | 3.1 | 20.8 | 9.06 | 10.81 | 9.57 | 0.001688 |
| 3 | 25 | 4 | 12.4 | 8.18 | 2 | 19.27 | 0.003603 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.94 | 3.58 | 1.48749 / 70.2 | element 1 |
| 2 | infinity | d2 | air |  |
| 3 | 32.564 | 1.7 | 1.7725 / 49.6 | element 2 |
| 4 | 8.816 | 4.66 | air |  |
| 5 | -48.057 | 1.2 | 1.7725 / 49.6 | element 3 |
| 6 | 26.292 | 1.87 | air |  |
| 7 | 19.503 | 2.22 | 1.84666 / 23.8 | element 4 |
| 8 | 65.791 | d8 | air |  |
| 9 | infinity | 1 | air | stop in the patent, stop |
| 10 | 17.55 | 2.28 | 1.6968 / 55.5 | 9 in the patent, element 5 |
| 11 | -144.569 | 0.87 | air | 10 in the patent |
| 12 | 10.563 | 3.97 | 1.48749 / 70.2 | 11 in the patent, element 6 |
| 13 | 8301.901 | 1 | 1.84666 / 23.8 | 12 in the patent, element 7 |
| 14 | 14.491 | 3.68 | air | 13 in the patent |
| 15 | 31.587 | 1.58 | 1.58913 / 61.2 | 14 in the patent, element 8, asphere |
| 16 | -72.123 | d16 | air | 15 in the patent |
| 17 | infinity | 15 | 1.51633 / 64.1 | 16 in the patent |
| 18 | infinity | d18 | air | 17 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | 0 | -2.245E-04 | -1.212E-06 | -3.709E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.5 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 14.83 | mm | 0.0593 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 14.5 | mm | 0.058 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 19.46 | mm | 0.0778 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 25 | mm | 0.1 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 29.16 | mm | 0.117 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
