# Zoom lens, 5 elements, 39.3 mm, f/3.6

- lens: US5168403A/table-5
- source: US5168403A
- example: Table 5, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 39.3
- f_number: 3.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Co., Ltd. from the patent "Zoom lens system". It has 5 elements and 3
aspheric surfaces. The focal length is 39.3 mm at f/3.6.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.078 | 1.8 | 1.5168 / 64.2 | element 1, conic |
| 2 | 276.227 | 0.87 | air |  |
| 3 | -18.044 | 1 | 1.77551 / 37.9 | element 2 |
| 4 | -102.95 | 4.675 | air |  |
| 5 | 27.314 | 3.5 | 1.5168 / 64.2 | element 3 |
| 6 | -16.223 | 12.202 | air | asphere |
| 7 | -35.276 | 4 | 1.7552 / 27.51 | element 4, asphere |
| 8 | -28.708 | 6 | air |  |
| 9 | -10.831 | 1.044 | 1.7495 / 50 | element 5, asphere |
| 10 | -41.196 | 9.954918 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 1.5 | 0 | 0 | 0 | 0 | 0 |
| 6 | -1 | 4.1708E-05 | 7.2248E-08 | -8.0125E-10 | -1.2351E-11 | 2.3096E-13 |
| 7 | 0 | 4.1282E-05 | 1.7308E-07 | -2.9099E-10 | -4.209E-11 | 3.922E-13 |
| 9 | 0 | 3.1957E-06 | 1.0038E-07 | -4.5587E-09 | -7.8343E-11 | 1.2848E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 39.3 | mm | 0.157 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
