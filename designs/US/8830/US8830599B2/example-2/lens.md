# Camera lens, 9 elements, 18.3 mm, f/2.51

- lens: US8830599B2/example-2
- source: US8830599B2
- example: Example 2, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.3
- f_number: 2.51
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Image-forming lens, and camera device and
portable information terminal device with the image-forming lens". It has 9 elements and 2 aspheric
surfaces. The focal length is 18.3 mm at f/2.51, with a half field of 38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.9 | 1.2 | 1.5891 / 61.2 | element 1 |
| 2 | 9.52 | 4.8 | air | asphere |
| 3 | -20.2 | 0.8 | 1.497 / 81.5 | element 2 |
| 4 | infinity | 0.1 | air | stop |
| 5 | 24.32 | 3.2 | 1.883 / 40.8 | element 3 |
| 6 | -19.09 | 0.8 | 1.8081 / 22.8 | element 4 |
| 7 | -76.21 | 2.2 | air |  |
| 8 | infinity | 4.4 | air | stop |
| 9 | 20.39 | 4.3 | 1.883 / 40.8 | element 5 |
| 10 | -14.29 | 0.8 | 1.5955 / 39.2 | element 6 |
| 11 | 29 | 3.4 | air |  |
| 12 | -13.24 | 0.8 | 1.8081 / 22.8 | element 7 |
| 13 | 46.53 | 3.6 | 1.883 / 40.8 | element 8 |
| 14 | -23.6 | 0.1 | air |  |
| 15 | -144.22 | 2.1 | 1.854 / 40.4 | element 9 |
| 16 | -26.9 | 12.8 | air | asphere |
| 17 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 18 | infinity | 0.412609 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.583 | 7.816E-05 | 7.063E-07 | 1.411E-08 | -2.787E-10 | 4.589E-12 |
| 16 | 0 | 8.436E-05 | -1.864E-07 | 1.048E-08 | -9.852E-11 | 3.891E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.3 | mm | 0.0732 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The field is the one the patent names for the invention as a whole, not next to the table.
- The spaces after surface 8, 16 of the patent change with the object distance. For an object at 200
  mm the patent prints 3.98 and 15.2. These do not fit that distance: they bring an object at 139 mm
  to a focus. So the lens is given at infinity only.
- The half field is the least one the text names for these examples (38 degrees or more), not one
  printed next to the table.
