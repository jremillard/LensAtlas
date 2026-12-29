# Zoom lens, 9 elements, 29 to 120 mm, f/3.8 to 12.8

- lens: US6433939B1/embodiment-1
- source: US6433939B1
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 120
- f_number: 3.8 to 12.8
- half_field_deg: 36.3 to 10.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 9
elements and 2 aspheric surfaces. The focal length is 29 to 120 mm at f/3.8 to 12.8, with a half
field of 36.3 to 10.1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 29 | 3.8 | 36.3 | 2.29 | 13.01 | 8.274291 |
| 2 | 50 | 6 | 22.9 | 9.57 | 7.1 | 26.642988 |
| 3 | 120 | 12.8 | 10.1 | 22.29 | 1.91 | 82.490751 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -65.396 | 1.5 | 1.846 / 23.8 | element 1 |
| 2 | -129.762 | 0.1 | air |  |
| 3 | 209.037 | 2.4 | 1.6 / 52.8 | element 2 |
| 4 | -58.221 | d4 | air |  |
| 5 | -18.907 | 1.51 | 1.83481 / 42.7 | element 3 |
| 6 | 12.706 | 4.94 | 1.79808 / 25.8 | element 4 |
| 7 | -99.121 | 0.35 | air |  |
| 8 | 19.932 | 4.13 | 1.48749 / 70.2 | element 5 |
| 9 | -11.217 | 2 | 1.84666 / 23.8 | element 6 |
| 10 | -59.077 | 1.19 | air |  |
| 11 | 51.75 | 2.83 | 1.73077 / 40.5 | element 7 |
| 12 | -16.95 | d12 | air | asphere |
| 13 | -68.356 | 2.85 | 1.58547 / 29.9 | element 8, asphere |
| 14 | -24.87 | 3.98 | air |  |
| 15 | -10.899 | 1.4 | 1.69 / 56.3 | element 9 |
| 16 | 185.621 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | 5.762E-05 | -7.034E-08 | 1.383E-09 |
| 13 | 0 | 5.776E-05 | -5.696E-08 | 3.428E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.28 | mm | 0.0331 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.62 | mm | 0.106 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 120 | mm | 0.48 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 82.42 | mm | 0.33 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
