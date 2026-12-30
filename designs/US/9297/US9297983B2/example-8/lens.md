# Camera lens, 6 elements, 23.7 mm

- lens: US9297983B2/example-8
- source: US9297983B2
- example: Example 8, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.7
- f_number: not given
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Imaging lens, imaging device and information
device". It has 6 elements and 2 aspheric surfaces. The focal length is 23.7 mm, with a half field
of 32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 32.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.243 | 1 | 1.6889 / 31.16 | element 1 |
| 2 | 28.177 | 0.89 | air | asphere |
| 3 | 20.469 | 2.96 | 1.83481 / 42.72 | element 2 |
| 4 | -16.646 | 0.1 | air |  |
| 5 | infinity | 4.41 | air | stop |
| 6 | -19.793 | 1.46 | 1.883 / 40.8 | element 3 |
| 7 | -13.437 | 3.41 | air |  |
| 8 | -9.843 | 1 | 1.9229 / 20.88 | element 4 |
| 9 | -22.245 | 0.1 | air |  |
| 10 | -109.555 | 3.38 | 1.8514 / 40.1 | element 5 |
| 11 | -10.743 | 2.56 | air | asphere |
| 12 | -16.519 | 1 | 1.5955 / 39.22 | element 6 |
| 13 | 67.7848 | 12.52 | air |  |
| 14 | infinity | 1.3 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.493313 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 2.11038 | 1.5247E-04 | 1.9472E-06 | -4.1778E-08 | 3.3666E-10 | 0 |
| 11 | -0.2896 | 5.8047E-05 | 3.621E-07 | -3.9256E-09 | 9.6925E-11 | -3.7963E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.7 | mm | 0.0948 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The field is the one the patent names for the invention as a whole, not next to the table.
- The space after surface 7, 11 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
