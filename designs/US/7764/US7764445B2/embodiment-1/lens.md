# Camera lens, 3 elements, 1.343 mm, f/3

- lens: US7764445B2/embodiment-1
- source: US7764445B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.343
- f_number: 3
- half_field_deg: 33
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical system". It has 3
elements and 2 aspheric surfaces. The focal length is 1.343 mm at f/3, with a half field of 33
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.8645 | 0.166 | 1.59 / 34 | element 1 |
| 2 | infinity | 0.4 | 1.52 / 54.5 |  |
| 3 | infinity | 0.123 | 1.48 / 48.5 | element 2 |
| 4 | 0.7106 | 0.1 | air | asphere |
| 5 | 0.7466 | 0.224 | 1.59 / 34 | element 3, asphere |
| 6 | infinity | 0.4 | 1.52 / 54.5 |  |
| 7 | infinity | 0.47 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | -14.2594 | 5.923E-01 | 3.2874E+00 | -7.8026E+00 |
| 5 | -10.8461 | 3.99E-02 | 4.377E-01 | -3.847E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.343 | mm | 0.006 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the stop may be in front of surface 1 or on it, and prints no distance.
