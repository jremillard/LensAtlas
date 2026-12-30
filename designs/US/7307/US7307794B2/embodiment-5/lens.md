# Zoom lens, 11 elements, 19 to 55.38 mm, f/3.6 to 6

- lens: US7307794B2/embodiment-5
- source: US7307794B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 19 to 55.38
- f_number: 3.6 to 6
- half_field_deg: 37.9 to 14.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 11 elements and one
aspheric surface. The focal length is 19 to 55.38 mm at f/3.6 to 6, with a half field of 37.9 to
14.2 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: behind surface 11, at the distance s11 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | s11 | d14 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 19 | 3.6 | 37.9 | 23.53 | 2.54 | 2.2 | 17.31 | 37.501337 |
| 2 | 55.38 | 6 | 14.2 | 2.5 | 17.65 | 17.31 | 2.2 | 58.584259 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.68 | 1.3 | 1.67603 / 57.9 | element 1 |
| 2 | 15.632 | 11.68 | air |  |
| 3 | -407.545 | 1.25 | 1.57135 / 65.5 | element 2 |
| 4 | 18.99 | 1.75 | air | asphere |
| 5 | 31.318 | 2.67 | 1.847 / 23.8 | element 3 |
| 6 | 59.821 | d6 | air |  |
| 7 | 46.984 | 2.99 | 1.52968 / 64.4 | element 4 |
| 8 | -38.015 | 0.1 | air |  |
| 9 | 23.9 | 3.84 | 1.5131 / 64.6 | element 5 |
| 10 | -29.23 | 1 | 1.84599 / 23.8 | element 6 |
| 11 | -103.953 | d11 | air |  |
| 12 | -48.128 | 1.98 | 1.80518 / 25.4 | element 7 |
| 13 | -17.925 | 1.2 | 1.74152 / 51.6 | element 8 |
| 14 | 38.262 | d14 | air |  |
| 15 | 359.48 | 2.91 | 1.63912 / 45.4 | element 9 |
| 16 | -24.482 | 0.1 | air |  |
| 17 | -5929.342 | 4.11 | 1.55394 / 43.4 | element 10 |
| 18 | -14.721 | 1.1 | 1.80518 / 25.4 | element 11 |
| 19 | -50.114 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -3.3967E-05 | -6.942E-08 | 1.2246E-10 | -9.4063E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 19 | mm | 0.076 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.5 | mm | 0.15 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 55.38 | mm | 0.222 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 58.53 | mm | 0.234 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent puts the variable diaphragm S 0.34 in front of surface 12. A second diaphragm FS
  of fixed size lies 0.2 behind surface 8; its size is not printed.
