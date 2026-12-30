# Camera lens, 7 elements, 1.9 mm, f/1.87

- lens: US9983389B2/embodiment-8
- source: US9983389B2
- example: Embodiment 8, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.9
- f_number: 1.87
- half_field_deg: 95
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly and electronic
apparatus including the same". It has 7 elements and 6 aspheric surfaces. The focal length is 1.9 mm
at f/1.87, with a half field of 95 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.951 | 1 | 1.835 / 42.72 | element 1 |
| 2 | 5.923 | 2.17 | air |  |
| 3 | 9.828 | 0.8 | 1.74 / 52.5 | element 2, asphere |
| 4 | 3 | 4.11 | air | asphere |
| 5 | -4.396 | 2.48 | 1.687 / 57.36 | element 3 |
| 6 | -9.01 | 0.1 | air |  |
| 7 | 6.05 | 1.32 | 1.813 / 25.11 | element 4, asphere |
| 8 | 42.854 | 0.5 | air | asphere |
| 9 | infinity | 2.39 | air | stop |
| 10 | 5.332 | 2.05 | 1.593 / 68.62 | element 5 |
| 11 | -3.947 | 0.4 | 1.847 / 23.78 | element 6 |
| 12 | 10.859 | 0.42 | air |  |
| 13 | 5.677 | 2.56 | 1.69 / 52.89 | element 7, asphere |
| 14 | -6.858 | 3.07 | air | asphere |
| 15 | infinity | 0.3 | 1.517 / 64.2 |  |
| 16 | infinity | 0.3 | air |  |
| 17 | infinity | 0.5 | 1.517 / 64.2 |  |
| 18 | infinity | 0.54 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.6521E-04 | 3.295791E-06 | -5.704228E-07 | 1.523762E-08 |
| 4 | -1 | 2.143847E-03 | 8.511204E-05 | 3.36009E-06 | -2.523962E-07 |
| 7 | 0 | 4.26925E-04 | 4.238474E-05 | 0 | 0 |
| 8 | 0 | 8.867001E-04 | 6.505277E-05 | 0 | 0 |
| 13 | 0 | -2.658305E-03 | 6.127894E-05 | -4.127637E-06 | -2.994694E-07 |
| 14 | 0 | 1.489622E-03 | -3.994775E-05 | 2.102051E-07 | -3.535486E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.9 | mm | 0.051 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The field is the one the patent names for the invention as a whole, not next to the table.
- The space after surface 18 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
- The stop, the F-number and the field were added in the second check from the text of the patent.
  The table marks surface 9 as the stop (ST). The program had taken the F-number of the next
  embodiment; the right one is printed above the table.
