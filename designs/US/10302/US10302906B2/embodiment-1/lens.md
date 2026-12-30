# Eyepiece, 4 elements, 20.1 mm

- lens: US10302906B2/embodiment-1
- source: US10302906B2
- example: Embodiment 1, in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.1
- f_number: not given
- half_field_deg: 14.5
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Shenzhen NED Optics Co., Ltd. from the patent "Eyepiece optical system for near-eye
display, and head-mounted display device". It has 4 elements and 5 aspheric surfaces. The focal
length is 20.1 mm, with a half field of 14.5 degrees.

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
- Half field: 14.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.39 | 2.8 | 1.63 / 63.8 | element 1, asphere |
| 2 | infinity | 0.1 | air |  |
| 3 | infinity | 14.6 | 1.85 / 23.8 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 39.25 | 1.1 | 1.65 / 21.7 | element 2, asphere |
| 6 | 38.53 | 0.6 | air | asphere |
| 7 | 12.56 | 3.5 | 1.77 / 50 | element 3, asphere |
| 8 | -33.89 | 0.7 | air | asphere |
| 9 | -18.76 | 1 | 1.78 / 25.7 | element 4 |
| 10 | 11.65 | 5.9 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | 1.76 |
| 5 | 21.49 |
| 6 | 22.90 |
| 7 | -1.11 |
| 8 | -28.26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.1 | mm | 0.0804 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent describes these surfaces as aspheres with the terms K, α2, α4, α6, but prints only K
  ("aspheric coefficient"). With K alone real rays far from the axis do not meet in one point, so
  the higher terms are missing in the patent.
