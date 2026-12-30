# Eyepiece, 6 elements, 17.8 mm

- lens: US12332501B2/embodiment-2
- source: US12332501B2
- example: Embodiment 2, in text.md
- type: eyepiece
- elements: 6
- surfaces: conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.8
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Shenzhen NED Optics Co., Ltd from the patent "Eyepiece optical system and
head-mounted display device". It has 6 elements with spherical surfaces only. The focal length is
17.8 mm.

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
| 1 | 32.4305 | 6.533362 | 1.774002 / 49.604291 | element 1, conic |
| 2 | -17.36203 | 3.247612 | air | conic |
| 3 | -5.269202 | 2.197733 | 1.761822 / 26.555686 | element 2, conic |
| 4 | -16.77116 | 0.3460343 | air | conic |
| 5 | -59.18699 | 4.981971 | 1.740999 / 52.676196 | element 3, conic |
| 6 | -15.00258 | 0.1000001 | air | conic |
| 7 | 17.76288 | 6.939857 | 1.802793 / 46.774142 | element 4, conic |
| 8 | -97.6503 | 0.4864206 | air | conic |
| 9 | 40.38309 | 1.999998 | 1.6355 / 23.784616 | element 5, conic |
| 10 | 11.8288 | 0.8972701 | air | conic |
| 11 | 13.50463 | 2.726281 | 1.589128 / 61.247611 | element 6, conic |
| 12 | 12.86075 | 4.563863 | air | conic, to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -7.231918 |
| 2 | -1.701368 |
| 3 | -1.542666 |
| 4 | -13.32712 |
| 5 | 6.513956 |
| 6 | -1.563014 |
| 7 | 0.4344087 |
| 8 | 19.6337 |
| 9 | 3.7448 |
| 10 | -2.896659 |
| 11 | -1.423038 |
| 12 | 0.2340736 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.8 | mm | 0.0712 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
