# Camera lens, 7 elements, 26 mm

- lens: US9297983B2/example-9
- source: US9297983B2
- example: Example 9, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26
- f_number: not given
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Imaging lens, imaging device and information
device". It has 7 elements and 2 aspheric surfaces. The focal length is 26 mm, with a half field of
32 degrees.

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
| 1 | -16.362 | 1 | 1.8467 / 23.77 | element 1, asphere |
| 2 | -67.915 | 0.1 | air |  |
| 3 | 30.544 | 2.5 | 1.883 / 40.8 | element 2 |
| 4 | -20.7579 | 0.1 | air |  |
| 5 | infinity | 4.74 | air | stop |
| 6 | -10.198 | 0.8 | 1.5955 / 39.24 | element 3 |
| 7 | 54.454 | 3.11 | 1.883 / 40.8 | element 4 |
| 8 | -14.721 | 3.62 | air |  |
| 9 | -14.435 | 0.8 | 1.80809 / 22.76 | element 5 |
| 10 | -25.787 | 2.43 | air |  |
| 11 | 128.626 | 3.44 | 1.85135 / 40.1 | element 6 |
| 12 | -18.8376 | 2.78 | air | asphere |
| 13 | -17.1852 | 1.2 | 1.72151 / 29.23 | element 7 |
| 14 | -495.639 | 10.12 | air |  |
| 15 | infinity | 1.3 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.544132 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.16027 | -1.0812E-05 | -8.747E-07 | 2.319E-08 | -2.831E-10 | 0 |
| 12 | 1.86379 | 8.402E-05 | -1.3126E-07 | 1.0935E-08 | -1.2076E-10 | 7.082E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26 | mm | 0.104 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The field is the one the patent names for the invention as a whole, not next to the table.
- The space after surface 8, 12 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
