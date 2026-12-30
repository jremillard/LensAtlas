# Eyepiece, 4 elements, 21.1 mm

- lens: US10302906B2/embodiment-4
- source: US10302906B2
- example: Embodiment 4, in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21.1
- f_number: not given
- half_field_deg: 13.5
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Shenzhen NED Optics Co., Ltd. from the patent "Eyepiece optical system for near-eye
display, and head-mounted display device". It has 4 elements and 6 aspheric surfaces. The focal
length is 21.1 mm, with a half field of 13.5 degrees.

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
- Half field: 13.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.03 | 2.3 | 1.68 / 55.2 | element 1, asphere |
| 2 | 13.64 | 1.3 | air | asphere |
| 3 | infinity | 16 | 1.81 / 25.5 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 8.07 | 2.3 | 1.63 / 23.3 | element 2, asphere |
| 6 | 4.35 | 1.2 | air | asphere |
| 7 | 6.12 | 7.5 | 1.53 / 55.7 | element 3, asphere |
| 8 | -20.2 | 0.5 | air | asphere |
| 9 | 15.22 | 2 | 1.69 / 31.2 | element 4 |
| 10 | 11.22 | 9.6 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -1.80 |
| 2 | -9.77 |
| 5 | -0.27 |
| 6 | -0.83 |
| 7 | -2.59 |
| 8 | -8.33 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.1 | mm | 0.0844 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent describes these surfaces as aspheres with the terms K, α2, α4, α6, but prints only K
  ("aspheric coefficient"). With K alone real rays far from the axis do not meet in one point, so
  the higher terms are missing in the patent.
