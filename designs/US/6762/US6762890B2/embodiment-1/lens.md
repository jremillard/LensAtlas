# Camera lens, 4 elements, 5.42 mm, f/2.9

- lens: US6762890B2/embodiment-1
- source: US6762890B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.42
- f_number: 2.9
- half_field_deg: 31.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Single focus lens". It has 4 elements
and 2 aspheric surfaces. The focal length is 5.42 mm at f/2.9, with a half field of 31.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.114 | 2.5 | 1.5434 / 47.2 | element 1 |
| 2 | 2.922 | 3.771 | air |  |
| 3 | infinity | 0.8 | air | stop |
| 4 | 5.195 | 2 | 1.8064 / 46.7 | element 2 |
| 5 | -8.306 | 1.608 | air |  |
| 6 | -3.267 | 0.6 | 1.855 / 23.8 | element 3 |
| 7 | 11.887 | 0.203 | air |  |
| 8 | 10.733 | 2 | 1.7469 / 49.2 | element 4, asphere |
| 9 | -3.72 | 4.436 | air | asphere |
| 10 | infinity | 1.3 | 1.5168 / 64.2 |  |
| 11 | infinity | -0.002082 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0.00139 | -3.62483E-03 | 2.20423E-04 | -9.17025E-06 | -6.78491E-07 |
| 9 | 0.16478 | 2.67298E-03 | -3.51457E-05 | 2.79867E-05 | -7.5927E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.42 | mm | 0.0217 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Index: the patent says that the index is at the d line, but 3 of the 5 materials are known glasses
  or plastics that have this index at the e line (546.1 nm), and 1 fits the d line. For example,
  1.5434 is the glass or plastic with 1.54072 at the d line. So the line named in the patent is
  probably wrong. It is kept here as printed.
