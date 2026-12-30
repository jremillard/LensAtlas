# Eyepiece, 6 elements, 15.45 mm

- lens: US12332501B2/embodiment-1
- source: US12332501B2
- example: Embodiment 1, in text.md
- type: eyepiece
- elements: 6
- surfaces: conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.45
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Shenzhen NED Optics Co., Ltd from the patent "Eyepiece optical system and
head-mounted display device". It has 6 elements with spherical surfaces only. The focal length is
15.45 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.06545 | 6.632873 | 1.729164 / 54.669031 | element 1, conic |
| 2 | -28.27888 | 1.053178 | air | conic |
| 3 | -9.195501 | 2.001998 | 1.639727 / 23.530454 | element 2, conic |
| 4 | -24.29432 | 0.1084755 | air | conic |
| 5 | -45.76347 | 3.757742 | 1.740999 / 52.676196 | element 3, conic |
| 6 | -14.11227 | 0.09999886 | air | conic |
| 7 | 15.25145 | 6.408605 | 1.816001 / 46.56921 | element 4, conic |
| 8 | 330.2366 | 0.9932179 | air | conic |
| 9 | -86.7479 | 1.999999 | 1.66059 / 20.401227 | element 5, conic |
| 10 | 14.4985 | 0.3477096 | air | conic |
| 11 | 14.92282 | 2.142428 | 1.802793 / 46.774142 | element 6, conic |
| 12 | 9.994115 | 4.037318 | air | conic, to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -23.64223 |
| 2 | 2.346406 |
| 3 | -1.502489 |
| 4 | -29.96748 |
| 5 | -5.644118 |
| 6 | -0.8523651 |
| 7 | 0.2317208 |
| 8 | -67.15394 |
| 9 | -868.2302 |
| 10 | -1.82642 |
| 11 | -2.258119 |
| 12 | -0.384136 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.45 | mm | 0.0618 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
