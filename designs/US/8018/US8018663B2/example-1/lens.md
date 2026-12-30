# Camera lens, 8 elements, 6 mm, f/1.92

- lens: US8018663B2/example-1
- source: US8018663B2
- example: Example 1, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6
- f_number: 1.92
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Image forming lens, camera and portable
information terminal". It has 8 elements and 2 aspheric surfaces. The focal length is 6 mm at
f/1.92, with a half field of 39 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.915 | 1.2 | 1.497 / 81.54 | element 1 |
| 2 | 6.474 | 2.28 | air |  |
| 3 | 10.587 | 1.27 | 1.51633 / 64.06 | element 2 |
| 4 | 5 | 11.43 | air | asphere |
| 5 | 17.508 | 3.51 | 1.691 / 54.82 | element 3 |
| 6 | -33.849 | 5.11 | air |  |
| 7 | infinity | 3.05 | air | stop |
| 8 | 39.197 | 3.05 | 1.497 / 81.54 | element 4 |
| 9 | -8.187 | 0.8 | 1.7847 / 26.29 | element 5 |
| 10 | -29.42 | 0.1 | air |  |
| 11 | 14.787 | 0.8 | 1.72825 / 28.46 | element 6 |
| 12 | 10.565 | 2.82 | 1.691 / 54.82 | element 7 |
| 13 | -33.173 | 2.4 | air |  |
| 14 | 17.744 | 1 | 1.51633 / 64.06 | element 8, asphere |
| 15 | 16.286 | 5.38 | air |  |
| 16 | infinity | 1.24 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.604735 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.82391 | 1.51453E-04 | -8.03748E-06 | 2.33697E-07 | -1.16222E-08 |
| 14 | -26.92849 | 9.33931E-05 | -1.79865E-05 | 3.06532E-07 | -3.57164E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
