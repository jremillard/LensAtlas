# Camera lens, 8 elements, 18.3 mm, f/2.54

- lens: US8526128B2/example-17
- source: US8526128B2
- example: Example 17, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.3
- f_number: 2.54
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Image-forming lens, and camera device and
portable information terminal device with the image-forming lens". It has 8 elements and 3 aspheric
surfaces. The focal length is 18.3 mm at f/2.54, with a half field of 38 degrees.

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
- Half field: 38 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.11 | 0.9 | 1.5891 / 61.2 | element 1, asphere |
| 2 | 9.52 | 3.7 | air | asphere |
| 3 | 32 | 1.8 | 1.883 / 40.8 | element 2 |
| 4 | 136.59 | 3.4 | air |  |
| 5 | -19.48 | 0.7 | 1.6989 / 30.1 | element 3 |
| 6 | 165.05 | 0.1 | air |  |
| 7 | 35.25 | 2.7 | 1.883 / 40.8 | element 4 |
| 8 | -25.61 | 2.2 | air |  |
| 9 | infinity | 5.92 | air | stop |
| 10 | 19.71 | 3.9 | 1.883 / 40.8 | element 5 |
| 11 | -12.32 | 0.7 | 1.6727 / 32.2 | element 6 |
| 12 | 20.23 | 3.5 | air |  |
| 13 | -12.16 | 0.8 | 1.8467 / 23.9 | element 7 |
| 14 | -40.98 | 0.1 | air |  |
| 15 | 105.45 | 3.6 | 1.8014 / 45.4 | element 8 |
| 16 | -16.04 | 14.94 | air | asphere |
| 17 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 18 | infinity | -0.497478 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.745E-05 | -1.449E-06 | 1.891E-08 | -1.165E-10 | 2.814E-13 | 0 | 0 |
| 2 | -0.4204 | 7.192E-05 | -2.089E-06 | 4.543E-08 | -9.522E-10 | 1.209E-11 | 3.593E-14 | -2.15E-15 |
| 16 | -0.1779 | 1.026E-04 | 1.606E-07 | 7.347E-09 | -9.187E-11 | 4.297E-13 | 0 | 0 |

| surface | A18 |
|---|---|
| 1 | 0 |
| 2 | 1.34E-17 |
| 16 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.3 | mm | 0.0732 | printed | lens table of Example 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 9, 16 of the patent change with the object distance. For an object at 200
  mm the patent prints 5.37 and 15.61. These do not fit that distance: they bring an object at 508
  mm to a focus. So the lens is given at infinity only.
- The half field is the least one the text names for these examples (38 degrees or more), not one
  printed next to the table.
