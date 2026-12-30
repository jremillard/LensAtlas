# Zoom lens, 12 elements, 28.97 to 135.291 mm, f/4.92 to 7.01

- lens: US6433938B1/embodiment-12
- source: US6433938B1
- example: Embodiment 12, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.97 to 135.291
- f_number: 4.92 to 7.01
- half_field_deg: 38.15 to 8.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 12 elements and
one aspheric surface. The focal length is 28.97 to 135.291 mm at f/4.92 to 7.01, with a half field of
38.15 to 8.7 degrees. The table gives 3 positions.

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
| 1 | 28.97 | 4.924 | 38.15 | 0.9 | 18.314 | 10.37 | 37.851258 |
| 2 | 62.25 | 6.283 | 18.55 | 15.825 | 8.014 | 4.353 | 59.182873 |
| 3 | 135.291 | 7.009 | 8.7 | 35.41 | 1.069 | 1.439 | 74.287526 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 214.871 | 2.7 | 1.80518 / 25.42 | element 1 |
| 2 | 65.661 | 6.55 | 1.48749 / 70.23 | element 2 |
| 3 | -195.522 | 0.2 | air |  |
| 4 | 47.433 | 4.75 | 1.65844 / 50.88 | element 3 |
| 5 | 160.735 | d5 | air |  |
| 6 | 348.794 | 1.6 | 1.7725 / 49.6 | element 4 |
| 7 | 16.32 | 4.176 | air |  |
| 8 | -64.926 | 1.55 | 1.72916 / 54.68 | element 5 |
| 9 | 32.049 | 0.2 | air |  |
| 10 | 25.457 | 3.45 | 1.84666 / 23.78 | element 6 |
| 11 | -157.386 | 0.9 | air |  |
| 12 | -36.496 | 1.35 | 1.7725 / 49.6 | element 7 |
| 13 | -124.523 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 41.115 | 2.8 | 1.48749 / 70.23 | element 8 |
| 16 | -48.637 | 0.2 | air |  |
| 17 | 27.28 | 2.8 | 1.48749 / 70.23 | element 9 |
| 18 | -2484.952 | 3.452 | air |  |
| 19 | -37.485 | 1.54 | 1.80809 / 22.76 | element 10 |
| 20 | -613.074 | d20 | air |  |
| 21 | 32.893 | 4.9 | 1.51633 / 64.14 | element 11 |
| 22 | -44.37 | 7.113 | air |  |
| 23 | 2810.285 | 1.7 | 1.75512 / 45.6 | element 12, asphere |
| 24 | 56.573 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 23 | 0 | -2.8223E-05 | -1.0444E-07 | 7.2762E-10 | -4.0745E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.97 | mm | 0.116 | printed | lens table of Embodiment 12 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.852 | mm | 0.151 | printed | lens table of Embodiment 12 in text.md |
| f_2 | focal length | position 2 | 62.25 | mm | 0.249 | printed | lens table of Embodiment 12 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 59.181 | mm | 0.237 | printed | lens table of Embodiment 12 in text.md |
| f_3 | focal length | position 3 | 135.291 | mm | 0.541 | printed | lens table of Embodiment 12 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 74.286 | mm | 0.297 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- A8 of surface 23: the patent prints 7.2762 x 10^12. The exponent -10 is taken: real rays focus
  four times better than with -12, and embodiments 1, 7 and 8 have an A8 of that size next to such
  an A10.
