# Zoom lens, 8 elements, 29 to 77 mm, f/3.3 to 5.9

- lens: US6757108B2/embodiment-3
- source: US6757108B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 77
- f_number: 3.3 to 5.9
- half_field_deg: 38.2 to 15.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 8 elements and one
aspheric surface. The focal length is 29 to 77 mm at f/3.3 to 5.9, with a half field of 38.2 to 15.7
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.5 behind surface 12, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d16 |
|---|---|---|---|---|---|
| 1 | 29 | 3.3 | 38.2 | 33.02 | 44.41562 |
| 2 | 41.29 | 4 | 28.4 | 17.83 | 55.07129 |
| 3 | 77 | 5.9 | 15.7 | 1.2 | 86.04323 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.042 | 1.2 | 1.70154 / 41.2 | element 1 |
| 2 | 21.212 | 5.93 | air |  |
| 3 | 65.233 | 1 | 1.6485 / 53 | element 2 |
| 4 | 21.292 | 4.68 | air |  |
| 5 | 32.593 | 3.77 | 1.78472 / 25.7 | element 3 |
| 6 | 74.551 | 0.1 | air |  |
| 7 | 65.153 | 2.1 | 1.52538 / 56.3 | element 4 |
| 8 | 65.239 | d8 | air | asphere |
| 9 | 33.142 | 2.77 | 1.61272 / 58.7 | element 5 |
| 10 | -2864.281 | 0.1 | air |  |
| 11 | 20.57 | 3.12 | 1.61405 / 55 | element 6 |
| 12 | 70.039 | 3.05 | air |  |
| 13 | -176.367 | 6.69 | 1.71736 / 29.5 | element 7 |
| 14 | 15.933 | 0.84 | air |  |
| 15 | 27.987 | 4.74 | 1.51742 / 52.4 | element 8 |
| 16 | -37.532 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | -1.0293E-05 | -2.1736E-08 | 6.5859E-11 | -3.5672E-13 | 3.3528E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 41.29 | mm | 0.165 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 77 | mm | 0.308 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 44.43 | mm | 0.178 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 55.09 | mm | 0.22 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 86.07 | mm | 0.344 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
