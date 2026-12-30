# Eyepiece, 6 elements, 18.3 mm

- lens: US12332501B2/embodiment-3
- source: US12332501B2
- example: Embodiment 3, in text.md
- type: eyepiece
- elements: 6
- surfaces: conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.3
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Shenzhen NED Optics Co., Ltd from the patent "Eyepiece optical system and
head-mounted display device". It has 6 elements with spherical surfaces only. The focal length is
18.3 mm.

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
| 1 | 26.87253 | 6.460155 | 1.774002 / 49.604291 | element 1, conic |
| 2 | -22.85204 | 3.129491 | air | conic |
| 3 | -6.22714 | 2.264785 | 1.761822 / 26.555686 | element 2, conic |
| 4 | -20.218 | 0.9231806 | air | conic |
| 5 | -57.02859 | 5.156383 | 1.740999 / 52.676196 | element 3, conic |
| 6 | -13.29786 | 0.09999844 | air | conic |
| 7 | 18.22608 | 6.305331 | 1.774002 / 49.604291 | element 4, conic |
| 8 | -428.7882 | 0.5136817 | air | conic |
| 9 | 46.02049 | 1.999998 | 1.6355 / 23.784616 | element 5, conic |
| 10 | 10.85231 | 0.4075988 | air | conic |
| 11 | 12.90032 | 2.578722 | 1.568883 / 62.960665 | element 6, conic |
| 12 | 12.25513 | 5.031843 | air | conic, to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -5.588363 |
| 2 | -1.630976 |
| 3 | -1.475402 |
| 4 | -18.12652 |
| 5 | 5.858847 |
| 6 | -1.556961 |
| 7 | 0.4642134 |
| 8 | -283.9893 |
| 9 | 4.960968 |
| 10 | -3.602109 |
| 11 | -1.508776 |
| 12 | 0.2016295 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.3 | mm | 0.0732 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
