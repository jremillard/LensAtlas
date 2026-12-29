# Zoom lens, 13 elements, 24.7 to 116.999 mm, f/3.64 to 5.71

- lens: US5585970A/embodiment-8
- source: US5585970A
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 116.999
- f_number: 3.64 to 5.71
- half_field_deg: 42.85 to 10.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens with high zoom ratio". It has 13
elements and 2 aspheric surfaces. The focal length is 24.7 to 116.999 mm at f/3.64 to 5.71, with a
half field of 42.85 to 10.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 24.6998 | 3.64 | 42.85 | 47.876 | 0.4945 | 19.158 | 37.872569 |
| 2 | 48.9996 | not given | not given | 17.1232 | 7.9384 | 10.9444 | 56.352189 |
| 3 | 116.9986 | 5.71 | 10.3 | 0.7618 | 26.6382 | 0.4381 | 93.508907 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -185.4736 | 1.7 | 1.744 / 45.06 | element 1 |
| 2 | 29.0248 | 4.8095 | air | asphere |
| 3 | 52.771 | 6.5 | 1.80518 / 25.36 | element 2 |
| 4 | -185.942 | 1.5 | 1.62041 / 60.35 | element 3 |
| 5 | 37.366 | d5 | air |  |
| 6 | 40.9787 | 1 | 1.80518 / 25.36 | element 4 |
| 7 | 26.5733 | 5.4843 | 1.48749 / 70.24 | element 5 |
| 8 | -946.8218 | 0.1 | air |  |
| 9 | 43.5588 | 6.6185 | 1.48749 / 70.24 | element 6 |
| 10 | -37.4191 | 1 | 1.8306 / 36.54 | element 7 |
| 11 | -102.2475 | 0.1 | air |  |
| 12 | 37.0885 | 3.8492 | 1.62041 / 60.35 | element 8 |
| 13 | -2401.0895 | d13 | air |  |
| 14 | infinity | 1.5 | air | stop |
| 15 | -313.1685 | 3.027 | 1.7552 / 27.64 | element 9 |
| 16 | -27.1198 | 1 | 1.51454 / 54.62 | element 10 |
| 17 | 55.5144 | 1.6638 | air |  |
| 18 | -50.6068 | 1 | 1.744 / 45.06 | element 11 |
| 19 | 209.4798 | d19 | air |  |
| 20 | 81.0024 | 5 | 1.48749 / 70.45 | element 12, asphere |
| 21 | -23.8966 | 1.335 | air |  |
| 22 | -20.6375 | 1.5 | 1.80518 / 25.36 | element 13 |
| 23 | -32.4297 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -7.932E-06 | -7.413E-09 | 9.211E-12 | -1.43E-14 |
| 20 | 0 | -1.262E-05 | -4.082E-10 | -9.722E-11 | 2.199E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.6998 | mm | 0.0988 | printed | lens table of Embodiment 8 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.8726 | mm | 0.151 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 48.9996 | mm | 0.196 | printed | lens table of Embodiment 8 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 56.3523 | mm | 0.225 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 116.9986 | mm | 0.468 | printed | lens table of Embodiment 8 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 93.509 | mm | 0.374 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
