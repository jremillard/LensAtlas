# Camera lens, 6 elements, 26.4 mm

- lens: US9297983B2/example-7
- source: US9297983B2
- example: Example 7, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26.4
- f_number: not given
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Imaging lens, imaging device and information
device". It has 6 elements and 2 aspheric surfaces. The focal length is 26.4 mm, with a half field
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
| 1 | 15.574 | 1.85 | 1.883 / 40.8 | element 1 |
| 2 | 43.982 | 0.92 | air |  |
| 3 | -31.152 | 0.8 | 1.72825 / 28.32 | element 2 |
| 4 | 22.142 | 0.63 | air |  |
| 5 | infinity | 3.48 | air | stop |
| 6 | 26.039 | 2.21 | 1.883 / 40.8 | element 3 |
| 7 | -26.039 | 3.63 | air |  |
| 8 | -13.631 | 0.8 | 1.7847 / 25.72 | element 4 |
| 9 | -99.156 | 1.5 | air |  |
| 10 | 87.034 | 3.5 | 1.8514 / 40.1 | element 5, asphere |
| 11 | -13.649 | 2.56 | air | asphere |
| 12 | -16.487 | 1 | 1.6727 / 32.17 | element 6 |
| 13 | 77.8469 | 11.81 | air |  |
| 14 | infinity | 1.3 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.463827 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | 0 | -3.9017E-05 | -2.6584E-07 | 0 | 0 | 0 |
| 11 | -0.11539 | 4.1275E-05 | 1.1468E-07 | -1.0716E-08 | 1.4729E-10 | -8.4211E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26.4 | mm | 0.106 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The field is the one the patent names for the invention as a whole, not next to the table.
- The space after surface 7, 11 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
