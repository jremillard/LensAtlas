# Zoom lens, 7 elements, 29 to 85.7 mm, f/5.7 to 11.3

- lens: US6510009B2/embodiment-8
- source: US6510009B2
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 85.7
- f_number: 5.7 to 11.3
- half_field_deg: 37.7 to 14.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide-angle zoom lens and photographing
apparatus using the same". It has 7 elements and 2 aspheric surfaces. The focal length is 29 to 85.7
mm at f/5.7 to 11.3, with a half field of 37.7 to 14.3 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 29 | 5.7 | 37.7 | 13.89944 | 7.117035 |
| 2 | 49.1 | 7.7 | 24.2 | 6.48384 | 28.782492 |
| 3 | 85.7 | 11.3 | 14.3 | 1.93303 | 68.111183 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -25.6473 | 2.8579 | 1.79952 / 42.22 | element 1 |
| 2 | 25.6473 | 0.4174 | air |  |
| 3 | 29.869 | 2.0562 | 1.52542 / 55.78 | element 2 |
| 4 | 45.3902 | 0.8598 | air | asphere |
| 5 | 43.9457 | 2.8234 | 1.51633 / 64.14 | element 3 |
| 6 | -23.1161 | 0.2672 | air |  |
| 7 | 72.8705 | 8.0385 | 1.48749 / 70.23 | element 4 |
| 8 | -12.1656 | 1 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -90.2176 | 2.7488 | 1.52542 / 55.78 | element 5, asphere |
| 11 | -46.7282 | 0.4711 | air |  |
| 12 | -39.7938 | 1.8597 | 1.48749 / 70.23 | element 6 |
| 13 | -24.7956 | 4.1137 | air |  |
| 14 | -11.5049 | 1.8 | 1.7432 / 49.34 | element 7 |
| 15 | -109.9862 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 1.9219E-04 | 4.5858E-07 | 2.0579E-08 |
| 10 | 0 | 4.509E-05 | -6.2618E-08 | 3.1309E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Embodiment 8 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.11678 | mm | 0.0285 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 49.1 | mm | 0.196 | printed | lens table of Embodiment 8 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 28.78177 | mm | 0.115 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 85.7 | mm | 0.343 | printed | lens table of Embodiment 8 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 68.10913 | mm | 0.272 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
