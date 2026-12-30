# Zoom lens, 12 elements, 18.6 to 53 mm, f/3.6 to 5.8

- lens: US7307794B2/embodiment-6
- source: US7307794B2
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 18.6 to 53
- f_number: 3.6 to 5.8
- half_field_deg: 38.6 to 14.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 12 elements and one
aspheric surface. The focal length is 18.6 to 53 mm at f/3.6 to 5.8, with a half field of 38.6 to
14.9 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: behind surface 12, at the distance s12 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | s12 | d15 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.6 | 3.6 | 38.6 | 25.39 | 3.7 | 2.2 | 15.4 | 38.138487 |
| 2 | 53 | 5.8 | 14.9 | 2.5 | 16.9 | 15.4 | 2.2 | 60.99716 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.371 | 1.3 | 1.62299 / 58.2 | element 1 |
| 2 | 17.392 | 8.63 | air |  |
| 3 | 95.918 | 1.2 | 1.62299 / 58.2 | element 2 |
| 4 | 24.643 | 0.15 | 1.52972 / 42.7 | element 3 |
| 5 | 19.324 | 2.5 | air | asphere |
| 6 | 34.368 | 2.79 | 1.84666 / 23.8 | element 4 |
| 7 | 66.576 | d7 | air |  |
| 8 | 112.115 | 2.49 | 1.51742 / 52.4 | element 5 |
| 9 | -39.999 | 0.1 | air |  |
| 10 | 20.29 | 3.9 | 1.48749 / 70.2 | element 6 |
| 11 | -33.635 | 1 | 1.84666 / 23.8 | element 7 |
| 12 | -109.808 | d12 | air |  |
| 13 | -43.692 | 2 | 1.84666 / 23.8 | element 8 |
| 14 | -17.366 | 1 | 1.7432 / 49.3 | element 9 |
| 15 | 39.082 | d15 | air |  |
| 16 | 128.598 | 2.96 | 1.60311 / 60.7 | element 10 |
| 17 | -28.314 | 0.1 | air |  |
| 18 | -970.537 | 4.56 | 1.53172 / 48.9 | element 11 |
| 19 | -14.777 | 1 | 1.80518 / 25.4 | element 12 |
| 20 | -34.986 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -3.1101E-05 | -6.1203E-08 | 5.0434E-11 | -5.7061E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.6 | mm | 0.0744 | printed | lens table of Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.14 | mm | 0.153 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 53 | mm | 0.212 | printed | lens table of Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 61.04 | mm | 0.244 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent puts the variable diaphragm S 1.5 in front of surface 13. A second diaphragm FS
  of fixed size lies 0.1 in front of surface 8; its size is not printed.
