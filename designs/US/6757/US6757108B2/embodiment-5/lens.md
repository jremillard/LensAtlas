# Zoom lens, 11 elements, 29 to 87 mm, f/3.6 to 5.9

- lens: US6757108B2/embodiment-5
- source: US6757108B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 87
- f_number: 3.6 to 5.9
- half_field_deg: 38.1 to 13.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 11 elements and one
aspheric surface. The focal length is 29 to 87 mm at f/3.6 to 5.9, with a half field of 38.1 to 13.7
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.5 behind surface 14, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d16 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 29 | 3.6 | 38.1 | 35.76 | 3.3 | 7.48 | 36.7192 |
| 2 | 52.93 | 4.5 | 22 | 12.08 | 6.38 | 5.27 | 52.47595 |
| 3 | 87 | 5.9 | 13.7 | 1.35 | 10.03 | 1.36 | 73.06504 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.072 | 1.2 | 1.60311 / 60.7 | element 1 |
| 2 | 19.951 | 8.83 | air |  |
| 3 | 116.727 | 1.5 | 1.6779 / 55.3 | element 2 |
| 4 | 35.217 | 0.7 | air |  |
| 5 | 38.618 | 3.5 | 1.84666 / 23.8 | element 3 |
| 6 | 91.125 | 0.2 | air |  |
| 7 | 63.982 | 3 | 1.58547 / 29.9 | element 4 |
| 8 | 47.372 | d8 | air | asphere |
| 9 | 25.175 | 4.45 | 1.58913 / 61.2 | element 5 |
| 10 | -57.616 | 0.1 | air |  |
| 11 | 31.872 | 4.64 | 1.51742 / 52.4 | element 6 |
| 12 | -28.042 | 1 | 1.80518 / 25.4 | element 7 |
| 13 | 236.003 | d13 | air |  |
| 14 | -108.075 | 7.29 | 1.80518 / 25.4 | element 8 |
| 15 | -14.004 | 1 | 1.8061 / 40.9 | element 9 |
| 16 | 37.963 | d16 | air |  |
| 17 | 4509.489 | 3.4 | 1.7725 / 49.6 | element 10 |
| 18 | -20.247 | 0.9 | air |  |
| 19 | -15.178 | 1 | 1.80518 / 25.4 | element 11 |
| 20 | -26.738 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -6.9482E-06 | -3.0673E-09 | -3.5008E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 52.93 | mm | 0.212 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 87 | mm | 0.348 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 36.7 | mm | 0.147 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 52.46 | mm | 0.21 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 73.02 | mm | 0.292 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
