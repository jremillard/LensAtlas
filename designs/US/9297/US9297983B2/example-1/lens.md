# Camera lens, 7 elements, 22.9 mm

- lens: US9297983B2/example-1
- source: US9297983B2
- example: Example 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 22.9
- f_number: not given
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Imaging lens, imaging device and information
device". It has 7 elements and 2 aspheric surfaces. The focal length is 22.9 mm, with a half field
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
| 1 | 50 | 1 | 1.5163 / 64.06 | element 1, asphere |
| 2 | 16.016 | 0.1 | air |  |
| 3 | 12.087 | 1.5 | 1.90366 / 31.32 | element 2 |
| 4 | 19.4401 | 0.61 | air |  |
| 5 | infinity | 3.35 | air | stop |
| 6 | -180.049 | 3.02 | 1.883 / 40.8 | element 3 |
| 7 | -7.822 | 0.8 | 1.92286 / 20.88 | element 4 |
| 8 | -17.146 | 3.18 | air |  |
| 9 | -12.171 | 0.8 | 1.61293 / 36.96 | element 5 |
| 10 | 19.617 | 4.98 | 1.8514 / 40.1 | element 6 |
| 11 | -13.785 | 3 | air | asphere |
| 12 | -19.2046 | 1.2 | 1.4875 / 70.45 | element 7 |
| 13 | 38.4397 | 9.53 | air |  |
| 14 | infinity | 1.3 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.492455 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -8.2634E-05 | -2.3878E-06 | 6.8109E-08 | -9.4678E-10 | 0 |
| 11 | 1.06147 | 1.2882E-04 | -3.0284E-07 | 3.6928E-08 | -5.2978E-10 | 4.0709E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22.9 | mm | 0.0916 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The field is the one the patent names for the invention as a whole, not next to the table.
- The space after surface 8, 11 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
