# Camera lens, 9 elements, 20.3 mm, f/2.55

- lens: US8526128B2/example-9
- source: US8526128B2
- example: Example 9, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.3
- f_number: 2.55
- half_field_deg: 35.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Image-forming lens, and camera device and
portable information terminal device with the image-forming lens". It has 9 elements and 2 aspheric
surfaces. The focal length is 20.3 mm at f/2.55, with a half field of 35.6 degrees.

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
- Half field: 35.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.42 | 0.9 | 1.6188 / 63.9 | element 1 |
| 2 | 10.31 | 4.8 | air | asphere |
| 3 | -19.37 | 0.8 | 1.497 / 81.5 | element 2 |
| 4 | 1198.3 | 0.1 | air |  |
| 5 | 25.45 | 3.5 | 1.883 / 40.8 | element 3 |
| 6 | -15.48 | 0.8 | 1.8467 / 23.8 | element 4 |
| 7 | -50.44 | 1.8 | air |  |
| 8 | infinity | 4.39 | air | stop |
| 9 | 21.94 | 4.1 | 1.883 / 40.8 | element 5 |
| 10 | -15.09 | 0.8 | 1.5814 / 40.7 | element 6 |
| 11 | 24.97 | 3.6 | air |  |
| 12 | -12.79 | 0.8 | 1.8467 / 23.8 | element 7 |
| 13 | 62.89 | 3.5 | 1.883 / 40.8 | element 8 |
| 14 | -21.04 | 0.1 | air |  |
| 15 | -95.87 | 2.1 | 1.854 / 40.4 | element 9 |
| 16 | -26.38 | 13.94 | air | asphere |
| 17 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 18 | infinity | 0.47674 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.395 | -4.702E-05 | 7.378E-07 | -4.847E-08 | 8.724E-10 | -7.929E-12 | 0 | 0 |
| 16 | 0 | 7.896E-05 | -1.45E-06 | 7.39E-08 | -1.951E-09 | 3.221E-11 | -3.238E-13 | 1.815E-15 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 16 | -4.343E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.3 | mm | 0.0812 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The field is the one the patent names for the invention as a whole, not next to the table.
- The spaces after surface 8, 16 of the patent change with the object distance. For an object at 200
  mm the patent prints 3.99 and 15.6. These do not fit that distance: they bring an object at 250 mm
  to a focus, which is about 300 mm from the image plane. So the lens is given at infinity only.
- The half field is the one the text names for this example.
