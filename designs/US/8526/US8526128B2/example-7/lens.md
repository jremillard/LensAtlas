# Camera lens, 9 elements, 17.5 mm, f/2.55

- lens: US8526128B2/example-7
- source: US8526128B2
- example: Example 7, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.5
- f_number: 2.55
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Image-forming lens, and camera device and
portable information terminal device with the image-forming lens". It has 9 elements and 2 aspheric
surfaces. The focal length is 17.5 mm at f/2.55, with a half field of 38 degrees.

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
| 1 | 17.74 | 0.9 | 1.4875 / 70.2 | element 1 |
| 2 | 8.08 | 5.4 | air | asphere |
| 3 | -18.54 | 0.8 | 1.72 / 43.7 | element 2 |
| 4 | -121.68 | 0.1 | air |  |
| 5 | 25.25 | 3 | 1.883 / 40.8 | element 3 |
| 6 | -19.77 | 0.2 | air |  |
| 7 | -17.74 | 0.8 | 1.8467 / 23.8 | element 4 |
| 8 | -32.72 | 2.2 | air |  |
| 9 | infinity | 4.44 | air | stop |
| 10 | 20.5 | 4.3 | 1.883 / 40.8 | element 5 |
| 11 | -13.27 | 0.8 | 1.6129 / 37 | element 6 |
| 12 | 32.41 | 3.2 | air |  |
| 13 | -12.68 | 0.8 | 1.8467 / 23.8 | element 7 |
| 14 | 48.44 | 3.4 | 1.883 / 40.8 | element 8 |
| 15 | -22.19 | 0.1 | air |  |
| 16 | -166.28 | 2.1 | 1.854 / 40.4 | element 9 |
| 17 | -26.3 | 13.07 | air | asphere |
| 18 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 19 | infinity | 0.464918 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.347 | 4.05E-05 | 8.163E-07 | -6.62E-10 | 2.008E-10 | 0 |
| 17 | 0 | 8.836E-05 | -1.803E-07 | 1.093E-08 | -1.094E-10 | 4.348E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.5 | mm | 0.07 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The field is the one the patent names for the invention as a whole, not next to the table.
- The spaces after surface 9, 17 of the patent change with the object distance. For an object at 200
  mm the patent prints 4.06 and 14.29. These do not fit that distance: they bring an object at 250
  mm to a focus, which is about 300 mm from the image plane. So the lens is given at infinity only.
- The half field is the least one the text names for these examples (38 degrees or more), not one
  printed next to the table.
