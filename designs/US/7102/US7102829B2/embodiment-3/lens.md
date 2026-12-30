# Zoom lens, 11 elements, 17.5 to 54 mm, f/3.6 to 5.88

- lens: US7102829B2/embodiment-3
- source: US7102829B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.5 to 54
- f_number: 3.6 to 5.88
- half_field_deg: 38.1 to 14.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup device
having zoom lens system". It has 11 elements and one aspheric surface. The focal length is 17.5 to
54 mm at f/3.6 to 5.88, with a half field of 38.1 to 14.25 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 | d17 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 17.5 | 3.6 | 38.1 | 32.55 | 1.47 | 8.49 | 34.363832 |
| 2 | 31.86 | not given | not given | 12.08 | 4.38 | 5.58 | 46.569804 |
| 3 | 54 | 5.88 | 14.25 | 2.63 | 7.85 | 2.11 | 64.878125 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.783 | 3.6 | 1.51633 / 64.1 | element 1 |
| 2 | 1466.008 | 0.12 | air |  |
| 3 | 63.138 | 1.7 | 1.622992 / 58.2 | element 2 |
| 4 | 13.852 | 8.6 | air |  |
| 5 | -206.618 | 1.3 | 1.622992 / 58.2 | element 3 |
| 6 | 26.703 | 0.12 | air |  |
| 7 | 19.567 | 3.1 | 1.84666 / 23.9 | element 4 |
| 8 | 31.787 | d8 | air |  |
| 9 | 165.349 | 1.8 | 1.517417 / 52.4 | element 5 |
| 10 | -32.899 | 0.5 | air |  |
| 11 | infinity | 2.5 | air | stop |
| 12 | 15.758 | 0.7 | 1.84666 / 23.9 | element 6 |
| 13 | 11.294 | 3.96 | 1.48749 / 70.2 | element 7 |
| 14 | -64.716 | d14 | air |  |
| 15 | -32.828 | 0.8 | 1.625882 / 35.7 | element 8 |
| 16 | 10.201 | 2.75 | 1.740769 / 27.8 | element 9 |
| 17 | 31.933 | d17 | air |  |
| 18 | -30.844 | 1.4 | 1.58306 / 30.2 | element 10 |
| 19 | -50.485 | 0.21 | air | asphere |
| 20 | -107.67 | 4 | 1.51633 / 64.1 | element 11 |
| 21 | -16.361 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 19 | 0 | 4.24038E-05 | 3.10416E-07 | -3.53201E-09 | 2.18966E-11 | 2.40267E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.5 | mm | 0.07 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 31.86 | mm | 0.127 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 54 | mm | 0.216 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
