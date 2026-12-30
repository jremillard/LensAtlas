# Camera lens, 7 elements, 1.92 mm, f/1.85

- lens: US9983389B2/embodiment-4
- source: US9983389B2
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.92
- f_number: 1.85
- half_field_deg: 97.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly and electronic
apparatus including the same". It has 7 elements and 4 aspheric surfaces. The focal length is 1.92
mm at f/1.85, with a half field of 97.5 degrees.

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
- Half field: 97.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.852 | 0.8 | 1.835 / 42.72 | element 1 |
| 2 | 6 | 1.9 | air |  |
| 3 | 8.842 | 0.8 | 1.74 / 52.5 | element 2, asphere |
| 4 | 3 | 3.88 | air | asphere |
| 5 | -4.3 | 2.5 | 1.618 / 63.39 | element 3 |
| 6 | -8.419 | 0.1 | air |  |
| 7 | 9.299 | 1.3 | 1.847 / 23.78 | element 4 |
| 8 | -37.126 | 0.5 | air |  |
| 9 | infinity | 2.3 | air | stop |
| 10 | 5.158 | 2 | 1.593 / 68.62 | element 5 |
| 11 | -4.179 | 0.5 | 1.847 / 23.78 | element 6 |
| 12 | 8.616 | 0.36 | air |  |
| 13 | 6.401 | 2.27 | 1.69 / 52.89 | element 7, asphere |
| 14 | -5.495 | 3.15 | air | asphere |
| 15 | infinity | 0.3 | 1.517 / 64.2 |  |
| 16 | infinity | 0.3 | air |  |
| 17 | infinity | 0.5 | 1.517 / 64.2 |  |
| 18 | infinity | 0.54 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.062954E-03 | 9.513122E-05 | -4.2725E-06 | 7.038841E-08 |
| 4 | -1 | 1.748946E-03 | 8.412154E-06 | 4.163666E-05 | -2.452467E-06 |
| 13 | 0 | -3.229336E-03 | 1.713128E-04 | -1.75586E-05 | 6.737792E-08 |
| 14 | 0 | 1.163219E-03 | 7.964022E-06 | 8.021292E-07 | -7.233551E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.92 | mm | 0.00768 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 18 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
- The stop, the F-number and the field were added in the second check from the text of the patent.
  The table marks surface 9 as the stop (ST). The program had taken the F-number of the next
  embodiment; the right one is printed above the table.
