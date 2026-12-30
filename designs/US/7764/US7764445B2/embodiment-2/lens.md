# Camera lens, 3 elements, 1.41 mm, f/3

- lens: US7764445B2/embodiment-2
- source: US7764445B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.41
- f_number: 3
- half_field_deg: 33
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical system". It has 3
elements and 3 aspheric surfaces. The focal length is 1.41 mm at f/3, with a half field of 33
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
| 1 | 0.9178 | 0.11 | 1.59 / 34 | element 1, asphere |
| 2 | infinity | 0.4 | 1.52 / 54.5 |  |
| 3 | infinity | 0.15 | 1.48 / 48.5 | element 2 |
| 4 | 0.6762 | 0.105 | air | asphere |
| 5 | 0.7212 | 0.22 | 1.59 / 34 | element 3, asphere |
| 6 | infinity | 0.4 | 1.52 / 54.6 |  |
| 7 | infinity | 0.55 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0.16 | -8.03E-02 | 0 | 0 |
| 4 | -20.6679 | 1.1443E+00 | -3.321E-01 | -2.1492E+00 |
| 5 | -12.3249 | 2.591E-01 | -1.614E-01 | 9.52E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.41 | mm | 0.006 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the stop may be in front of surface 1 or on it, and prints no distance.
