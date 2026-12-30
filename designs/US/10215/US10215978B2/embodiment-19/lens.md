# Eyepiece, 4 elements, 18.7 mm

- lens: US10215978B2/embodiment-19
- source: US10215978B2
- example: Embodiment 19, in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.7
- f_number: not given
- half_field_deg: 25
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by SHENZHEN NED OPTICS CO., LTD. from the patent "Eyepiece optical system with large
field-of-view angle and head-mounted display apparatus". It has 4 elements and 6 aspheric surfaces.
The focal length is 18.7 mm, with a half field of 25 degrees.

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
- Half field: 25.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.86 | 5 | 1.492 / 57.3 | element 1, asphere |
| 2 | -34.21 | 3.2 | air | asphere |
| 3 | -4.75 | 1.2 | 1.582 / 30.2 | element 2, asphere |
| 4 | 834.45 | 1.8 | air | asphere |
| 5 | 13.68 | 5.9 | 1.492 / 57.3 | element 3, asphere |
| 6 | -9.64 | 0.1 | air | asphere |
| 7 | 16.2 | 4.3 | 1.744 / 44.9 | element 4 |
| 8 | 25 | 12.3 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -2.29 |
| 2 | 4.26 |
| 3 | -1.86 |
| 4 | -8.01 |
| 5 | -11.62 |
| 6 | -2.60 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.7 | mm | 0.0748 | printed | lens table of Embodiment 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent describes these surfaces as aspheres with the terms K, α2, α4, α6, but prints only K
  ("aspheric coefficient"). With K alone real rays far from the axis do not meet in one point, so
  the higher terms are missing in the patent.
