# Camera lens, 9 elements, 5.9 mm, f/2.04

- lens: US8018663B2/example-2
- source: US8018663B2
- example: Example 2, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.9
- f_number: 2.04
- half_field_deg: 39.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Image forming lens, camera and portable
information terminal". It has 9 elements and 2 aspheric surfaces. The focal length is 5.9 mm at
f/2.04, with a half field of 39.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.229 | 1.2 | 1.713 / 53.87 | element 1 |
| 2 | 6.993 | 2.34 | air |  |
| 3 | 11.666 | 1.46 | 1.51633 / 64.06 | element 2 |
| 4 | 5 | 13.88 | air | asphere |
| 5 | 12.778 | 2.42 | 1.8061 / 40.93 | element 3 |
| 6 | -8.157 | 0.8 | 1.85026 / 32.27 | element 4 |
| 7 | -32.381 | 2.55 | air |  |
| 8 | infinity | 3 | air | stop |
| 9 | 15.291 | 2.12 | 1.497 / 81.54 | element 5 |
| 10 | -6.828 | 0.8 | 1.68893 / 31.07 | element 6 |
| 11 | -548.914 | 0.63 | air |  |
| 12 | -9.532 | 0.8 | 1.71736 / 29.52 | element 7 |
| 13 | 12.818 | 1.94 | 1.83481 / 42.71 | element 8 |
| 14 | -39.742 | 0.1 | air |  |
| 15 | 24.958 | 1.95 | 1.76802 / 49.24 | element 9, asphere |
| 16 | -13.517 | 6.19 | air |  |
| 17 | infinity | 1.24 | 1.5168 / 64.2 |  |
| 18 | infinity | 0.595739 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.41935 | -5.4208E-05 | -2.48263E-05 | 7.57412E-07 | -2.30755E-08 |
| 15 | 0 | -3.94481E-04 | 7.14419E-07 | 6.43089E-08 | -2.58953E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.9 | mm | 0.051 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
