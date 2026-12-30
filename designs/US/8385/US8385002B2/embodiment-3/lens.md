# Zoom lens, 12 elements, 18.55 mm

- lens: US8385002B2/embodiment-3
- source: US8385002B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.55
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Zoom lens and photographing
apparatus". It has 12 elements and one aspheric surface. The focal length is 18.55 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.259 | 2 | 1.80518 / 25.43 | element 1 |
| 2 | 39.809 | 4.93 | 1.6968 / 55.53 | element 2 |
| 3 | 860.809 | 1.847 | air |  |
| 4 | 79.706 | 1.2 | 1.713 / 53.87 | element 3 |
| 5 | 10.645 | 6.4 | air |  |
| 6 | -51.94 | 1.1 | 1.6779 / 55.34 | element 4 |
| 7 | 27.617 | 0.19 | air |  |
| 8 | 18.534 | 4.41 | 1.80518 / 25.43 | element 5 |
| 9 | 82.504 | 15.874 | air |  |
| 10 | 132.15 | 1.8 | 1.6779 / 55.34 | element 6 |
| 11 | -37.919 | 2.51 | air |  |
| 12 | infinity | 0.1 | air | stop |
| 13 | 13.288 | 3.43 | 1.51633 / 64.14 | element 7 |
| 14 | -32.398 | 0.68 | 1.80518 / 25.43 | element 8 |
| 15 | 59.635 | 3.27 | air |  |
| 16 | 122.239 | 2.59 | 1.8061 / 40.93 | element 9 |
| 17 | -18.348 | 0.55 | 1.7432 / 49.34 | element 10 |
| 18 | 50.261 | 5.708 | air |  |
| 19 | 30.419 | 3.32 | 1.58313 / 59.39 | element 11 |
| 20 | -27.758 | 1.69 | air | asphere |
| 21 | -24.094 | 1.56 | 1.79952 / 42.22 | element 12 |
| 22 | -402.408 | 21.07 | air |  |
| 23 | infinity | 2.24 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 20 | -1 | 7.56671E-05 | 3.60183E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.55 | mm | 0.0742 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 3, 9, 11, 18, 22 of the patent is variable. The lens is given at one
  setting only, the first that the patent prints.
