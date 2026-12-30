# Camera lens, 9 elements, 6 mm, f/1.96

- lens: US8018663B2/example-4
- source: US8018663B2
- example: Example 4, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6
- f_number: 1.96
- half_field_deg: 39.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Image forming lens, camera and portable
information terminal". It has 9 elements and 2 aspheric surfaces. The focal length is 6 mm at
f/1.96, with a half field of 39.1 degrees.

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
- Half field: 39.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.683 | 1.2 | 1.48749 / 70.24 | element 1 |
| 2 | 7.43 | 2.64 | air |  |
| 3 | 16 | 1.2 | 1.51633 / 64.06 | element 2 |
| 4 | 4.763 | 3.85 | air | asphere |
| 5 | 25.619 | 1.42 | 1.83481 / 42.71 | element 3 |
| 6 | 127.934 | 8.75 | air |  |
| 7 | 32.911 | 1.59 | 1.66672 / 48.32 | element 4 |
| 8 | -23.844 | 0.7 | air |  |
| 9 | infinity | 5.16 | air | stop |
| 10 | 13.187 | 2.36 | 1.497 / 81.54 | element 5 |
| 11 | -10.11 | 1 | 1.72047 / 34.71 | element 6 |
| 12 | -19.398 | 0.5 | air |  |
| 13 | 30.091 | 1.65 | 1.7552 / 27.51 | element 7 |
| 14 | 8 | 1.49 | 1.497 / 81.54 | element 8 |
| 15 | 15.165 | 1.2 | air |  |
| 16 | 13.879 | 2 | 1.51633 / 64.06 | element 9, asphere |
| 17 | -31.006 | 6.96 | air |  |
| 18 | infinity | 1.24 | 1.5168 / 64.2 |  |
| 19 | infinity | 0.599798 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.40687 | -3.60864E-04 | -2.38402E-05 | 6.28983E-07 | -2.42525E-08 |
| 16 | 0 | -4.01894E-04 | 3.25574E-06 | -2.4148E-07 | 3.20689E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
