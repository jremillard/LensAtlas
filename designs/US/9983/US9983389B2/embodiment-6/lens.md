# Camera lens, 9 elements, 1.16 mm, f/2.09

- lens: US9983389B2/embodiment-6
- source: US9983389B2
- example: Embodiment 6, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.16
- f_number: 2.09
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly and electronic
apparatus including the same". It has 9 elements and 6 aspheric surfaces. The focal length is 1.16
mm at f/2.09, with a half field of 90 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.846 | 2 | 1.773 / 49.62 | element 1 |
| 2 | 18.096 | 1.01 | air |  |
| 3 | 13.874 | 0.7 | 1.835 / 42.72 | element 2 |
| 4 | 4.561 | 2.43 | air |  |
| 5 | 28.861 | 0.6 | 1.747 / 45.98 | element 3, asphere |
| 6 | 2.507 | 2.32 | air | asphere |
| 7 | -4.523 | 0.6 | 1.593 / 65.92 | element 4 |
| 8 | 5.701 | 0.49 | air |  |
| 9 | 3.735 | 2.5 | 1.805 / 40.9 | element 5, asphere |
| 10 | -6.521 | 2 | air | asphere |
| 11 | infinity | 1 | air | stop |
| 12 | 4.289 | 1.3 | 1.635 / 61.64 | element 6 |
| 13 | -2.348 | 0.3 | 1.514 / 42.83 | element 7 |
| 14 | -3 | 0.3 | 1.846 / 23.49 | element 8 |
| 15 | 6.628 | 0.27 | air |  |
| 16 | 3.52 | 1.6 | 1.688 / 53.49 | element 9, asphere |
| 17 | -4.789 | 0.95 | air | asphere |
| 18 | infinity | 0.3 | 1.517 / 64.2 |  |
| 19 | infinity | 0.3 | air |  |
| 20 | infinity | 0.5 | 1.517 / 64.2 |  |
| 21 | infinity | 0.52 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | 6.726419E-03 | -6.098451E-04 | 3.809553E-05 | -1.828694E-06 | 4.028924E-08 |
| 6 | -0.99891 | 8.911296E-03 | 1.086895E-03 | -2.525046E-04 | 4.484948E-05 | -6.62293E-06 |
| 9 | 0 | -4.495174E-03 | 3.087071E-04 | -7.387043E-05 | 0 | 0 |
| 10 | 0 | 2.97327E-03 | -2.102152E-05 | -3.552921E-05 | 0 | 0 |
| 16 | 0 | -8.103281E-03 | 7.473062E-04 | -5.655188E-05 | 0 | 0 |
| 17 | 0 | 5.857227E-03 | 4.502287E-04 | -2.698783E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.16 | mm | 0.006 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 21 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
- The stop, the F-number and the field were added in the second check from the text of the patent.
  The table marks surface 11 as the stop (ST). The program had taken the F-number of the next
  embodiment; the right one is printed above the table.
