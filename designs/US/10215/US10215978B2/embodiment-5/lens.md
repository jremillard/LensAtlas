# Eyepiece, 3 elements, 20.1 mm

- lens: US10215978B2/embodiment-5
- source: US10215978B2
- example: Embodiment 5, in text.md
- type: eyepiece
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.1
- f_number: not given
- half_field_deg: 24
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by SHENZHEN NED OPTICS CO., LTD. from the patent "Eyepiece optical system with large
field-of-view angle and head-mounted display apparatus". It has 3 elements and 6 aspheric surfaces.
The focal length is 20.1 mm, with a half field of 24 degrees.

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
- Half field: 24.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.9 | 5.5 | 1.772 / 50 | element 1, asphere |
| 2 | -13 | 2 | air | asphere |
| 3 | -6.26 | 1.2 | 1.722 / 29.2 | element 2, asphere |
| 4 | 16.65 | 3.2 | air | asphere |
| 5 | 12.88 | 6 | 1.772 / 50 | element 3, asphere |
| 6 | -23.27 | 12.1 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -6.69 |
| 2 | -0.56 |
| 3 | -4.55 |
| 4 | 1.71 |
| 5 | -10.69 |
| 6 | 0.81 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.1 | mm | 0.0804 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent describes these surfaces as aspheres with the terms K, α2, α4, α6, but prints only K
  ("aspheric coefficient"). With K alone real rays far from the axis do not meet in one point, so
  the higher terms are missing in the patent.
