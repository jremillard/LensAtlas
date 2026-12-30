# Camera lens, 8 elements, 18.3 mm, f/2.56

- lens: US8526128B2/example-13
- source: US8526128B2
- example: Example 13, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.3
- f_number: 2.56
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Image-forming lens, and camera device and
portable information terminal device with the image-forming lens". It has 8 elements and 3 aspheric
surfaces. The focal length is 18.3 mm at f/2.56, with a half field of 38 degrees.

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
- Half field: 38 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.77 | 1.1 | 1.5163 / 64.1 | element 1, asphere |
| 2 | 9.53 | 4.9 | air | asphere |
| 3 | 32.35 | 1.7 | 1.883 / 40.8 | element 2 |
| 4 | 133.8 | 1.7 | air |  |
| 5 | -17.05 | 0.9 | 1.62 / 36.3 | element 3 |
| 6 | 17.77 | 3 | 1.883 / 40.8 | element 4 |
| 7 | -29.7 | 2.2 | air |  |
| 8 | infinity | 5.58 | air | stop |
| 9 | 22.92 | 4.2 | 1.883 / 40.8 | element 5 |
| 10 | -11.87 | 0.8 | 1.6727 / 32.2 | element 6 |
| 11 | 30.47 | 2.9 | air |  |
| 12 | -15.38 | 0.8 | 1.8467 / 23.9 | element 7 |
| 13 | -129.05 | 0.1 | air |  |
| 14 | 72.46 | 3.8 | 1.8014 / 45.4 | element 8 |
| 15 | -16.82 | 14.26 | air | asphere |
| 16 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.479174 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -5.163 | 1.99E-04 | -3.715E-06 | 5.008E-08 | -3.466E-10 | 1.083E-12 | 0 | 0 |
| 2 | 0.188 | 1.317E-04 | -5.317E-06 | 6.213E-08 | -6.522E-10 | 1.333E-12 | 1.496E-13 | -3.28E-15 |
| 15 | 0.4582 | 1.119E-04 | 2.677E-07 | 6.947E-09 | -9.656E-11 | 4.708E-13 | 0 | 0 |

| surface | A18 |
|---|---|
| 1 | 0 |
| 2 | 1.898E-17 |
| 15 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.3 | mm | 0.0732 | printed | lens table of Example 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The field is the one the patent names for the invention as a whole, not next to the table.
- The space after surface 8, 15 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
- The half field is the least one the text names for these examples (38 degrees or more), not one
  printed next to the table.
