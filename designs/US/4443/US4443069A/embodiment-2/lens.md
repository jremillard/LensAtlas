# Camera lens, 4 elements, 100 mm, f/4

- lens: US4443069A/embodiment-2
- source: US4443069A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Compact camera lens system with a short
overall length". It has 4 elements and 2 aspheric surfaces. The focal length is 100 mm at f/4, with
a half field of 31.5 degrees.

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
- Half field: 31.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.1846 | 9.9946 | 1.6583 / 57.33 | element 1 |
| 2 | 73.204 | 2.8371 | air |  |
| 3 | -153.5466 | 3.1983 | 1.80518 / 25.43 | element 2 |
| 4 | 62.2243 | 3.8006 | air |  |
| 5 | 62.2966 | 8.5829 | 1.58144 / 40.75 | element 3 |
| 6 | -77.7617 | 15.84 | air |  |
| 7 | -15.1909 | 6.3074 | 1.49109 / 57 | element 4, asphere |
| 8 | -24.4789 | 45.388532 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -6.1436E-07 | -1.9539E-08 | -3.252E-11 | -2.5506E-12 |
| 8 | 0 | -2.688E-06 | -4.6125E-09 | -3.0442E-11 | -1.1168E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |
| f_element4 | focal length of element 4 in air |  | -105 | mm | 0.84 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
