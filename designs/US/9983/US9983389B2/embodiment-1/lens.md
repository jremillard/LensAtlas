# Camera lens, 7 elements, 1.91 mm, f/1.85

- lens: US9983389B2/embodiment-1
- source: US9983389B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.91
- f_number: 1.85
- half_field_deg: 95
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly and electronic
apparatus including the same". It has 7 elements and 6 aspheric surfaces. The focal length is 1.91
mm at f/1.85, with a half field of 95 degrees.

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
| 1 | 13.441 | 0.8 | 1.835 / 42.72 | element 1 |
| 2 | 4.967 | 2.12 | air |  |
| 3 | 12.233 | 0.75 | 1.74 / 59.1 | element 2, asphere |
| 4 | 3.016 | 3.05 | air | asphere |
| 5 | -4.55 | 2.3 | 1.804 / 46.5 | element 3 |
| 6 | -10 | 0.58 | air |  |
| 7 | 6.615 | 1.9 | 1.805 / 40.9 | element 4, asphere |
| 8 | -13.478 | 1.4 | air | asphere |
| 9 | infinity | 0.11 | 1.511 / 56.16 |  |
| 10 | infinity | 1.8 | air |  |
| 11 | 5.196 | 2.2 | 1.618 / 63.39 | element 5 |
| 12 | -3.5 | 0.45 | 1.847 / 23.78 | element 6 |
| 13 | 7.906 | 0.75 | air |  |
| 14 | 5.025 | 2.8 | 1.689 / 52.67 | element 7, asphere |
| 15 | -8.064 | 1.81 | air | asphere |
| 16 | infinity | 0.5 | 1.517 / 64.2 |  |
| 17 | infinity | 0.52 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 1.831003E-03 | -3.217512E-04 | 2.549459E-05 | -1.006344E-06 | 1.5888E-08 |
| 4 | -1 | 4.787824E-03 | 2.620185E-04 | -1.585471E-04 | 2.794546E-05 | -1.452945E-06 |
| 7 | 0 | -2.686071E-04 | 2.524613E-05 | -3.57246E-06 | 0 | 0 |
| 8 | 0 | 7.391219E-04 | 5.583116E-06 | -2.282075E-06 | 0 | 0 |
| 14 | 0 | -2.943548E-03 | 4.49706E-05 | -1.260481E-06 | 0 | 0 |
| 15 | 0 | 1.399891E-03 | -1.114917E-04 | 4.880255E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.91 | mm | 0.00764 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 17 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
- The stop, the F-number and the field were added in the second check from the text of the patent.
  The table marks surface 9 as the stop (ST). The program had taken the F-number of the next
  embodiment; the right one is printed above the table.
