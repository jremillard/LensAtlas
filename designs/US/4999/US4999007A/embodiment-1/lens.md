# Zoom lens, 5 elements, 7.21 to 20.4 mm, f/2.8 to 4.5

- lens: US4999007A/embodiment-1
- source: US4999007A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.21 to 20.4
- f_number: 2.8 to 4.5
- half_field_deg: 30.5 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 5 elements
and 2 aspheric surfaces. The focal length is 7.21 to 20.4 mm at f/2.8 to 4.5, with a half field of
30.5 to 12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d5 | d11 |
|---|---|---|---|---|---|---|
| 1 | 7.21 | 2.8 | 30.5 | 28.76 | 12.233 | 17.620359 |
| 2 | 12 | not given | not given | 10.574 | 8.181 | 21.672217 |
| 3 | 20.4 | 4.5 | 12 | 3.9 | 1.1 | 28.752932 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -233.7665 | 3 | 1.49216 / 57.5 | element 1, asphere |
| 2 | 7.8592 | 4.619 | air |  |
| 3 | 10.4222 | 3 | 1.5832 / 30.45 | element 2 |
| 4 | 13.9521 | d4 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | 13.5633 | 4.1711 | 1.697 / 48.51 | element 3 |
| 7 | -22.54 | 2.34 | air |  |
| 8 | -8.6821 | 1.2 | 1.5832 / 30.45 | element 4 |
| 9 | 9.6628 | 0.6199 | air |  |
| 10 | 13.0467 | 3.9981 | 1.49216 / 57.5 | element 5 |
| 11 | -8.2939 | d11 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 6.0904E-05 | 1.2875E-07 | 4.7724E-10 |
| 11 | 0 | 8.3648E-05 | 4.1216E-07 | -6.61E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.21 | mm | 0.0288 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 12 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 20.4 | mm | 0.0816 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
