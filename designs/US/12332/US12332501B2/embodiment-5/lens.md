# Eyepiece, 6 elements, 18.04 mm

- lens: US12332501B2/embodiment-5
- source: US12332501B2
- example: Embodiment 5, in text.md
- type: eyepiece
- elements: 6
- surfaces: conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.04
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Shenzhen NED Optics Co., Ltd from the patent "Eyepiece optical system and
head-mounted display device". It has 6 elements with spherical surfaces only. The focal length is
18.04 mm.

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
| 1 | 34.59 | 7.054619 | 1.743306 / 49.335808 | element 1, conic |
| 2 | -18.29531 | 4.630236 | air | conic |
| 3 | -4.616121 | 2.774167 | 1.6355 / 23.784616 | element 2, conic |
| 4 | -16.25889 | 0.09994897 | air | conic |
| 5 | -69.67647 | 5.616324 | 1.6779 / 54.896588 | element 3, conic |
| 6 | -16.56895 | 0.09991853 | air | conic |
| 7 | 18.04335 | 7.868655 | 1.743306 / 49.335808 | element 4, conic |
| 8 | -62.99835 | 0.318712 | air | conic |
| 9 | 39.88752 | 2.149302 | 1.6355 / 23.784616 | element 5, conic |
| 10 | 20.19475 | 0.09999348 | air | conic |
| 11 | 14.84772 | 2.805663 | 1.534984 / 55.795531 | element 6, conic |
| 12 | 15.05697 | 4.872395 | air | conic, to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -9.885652 |
| 2 | -1.716466 |
| 3 | -1.540226 |
| 4 | -13.74345 |
| 5 | 5.999989 |
| 6 | -1.486587 |
| 7 | 0.388889 |
| 8 | 14.29674 |
| 9 | 5.449177 |
| 10 | -10.36531 |
| 11 | -1.998219 |
| 12 | 0.3190421 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.04 | mm | 0.0722 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
