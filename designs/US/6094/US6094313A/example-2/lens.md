# Camera lens, 11 elements, 36.55 mm, f/3.52

- lens: US6094313A/example-2
- source: US6094313A
- example: Example 2, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.55
- f_number: 3.52
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 11 elements
and 4 aspheric surfaces. The focal length is 36.55 mm at f/3.52.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -40.75595 | 1.45 | 1.7495 / 35.3 | element 1 |
| 2 | -81.60634 | 0.1 | air |  |
| 3 | 1366.43229 | 3.6 | 1.497 / 81.6 | element 2 |
| 4 | -42.87094 | 0.1 | air |  |
| 5 | 26.03176 | 3.5 | 1.497 / 81.6 | element 3 |
| 6 | 54.32586 | 1.41703 | air |  |
| 7 | -40.33227 | 1.2 | 1.744 / 44.8 | element 4 |
| 8 | 16.97173 | 1.05 | air |  |
| 9 | 26.07554 | 2.65 | 1.84666 / 23.8 | element 5 |
| 10 | -43.90229 | 4.93941 | air | asphere |
| 11 | infinity | 0.75 | air | stop |
| 12 | 204.25358 | 3.45 | 1.48749 / 70.2 | element 6 |
| 13 | -11.38989 | 0.1 | air | asphere |
| 14 | -13.73086 | 1.2 | 1.801 / 35 | element 7 |
| 15 | 11.29168 | 7.5 | 1.6516 / 58.5 | element 8 |
| 16 | -93.46173 | 1.534 | air | asphere |
| 17 | 344.96551 | 3.5 | 1.6779 / 55.3 | element 9 |
| 18 | -15.82079 | 19.04854 | air |  |
| 19 | -42.07497 | 3.6 | 1.84666 / 23.8 | element 10 |
| 20 | -19.64084 | 1.128 | air |  |
| 21 | -15.40855 | 1.6 | 1.7725 / 49.6 | element 11, asphere |
| 22 | 56.68411 | 8.577019 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -3.09596E-06 | 1.11174E-07 | -3.08077E-09 | 3.34129E-11 |
| 13 | 0 | 6.92497E-05 | 5.57752E-07 | -7.05724E-09 | 1.48072E-10 |
| 16 | 0 | 6.85988E-06 | 4.6736E-08 | -2.20779E-09 | 7.73062E-12 |
| 21 | 0 | 2.5779E-05 | 7.8006E-08 | -1.5033E-10 | 1.7915E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.55 | mm | 0.146 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6, 10, 18 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
