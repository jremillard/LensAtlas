# Camera lens, 7 elements, 25.8 mm

- lens: US9297983B2/example-10
- source: US9297983B2
- example: Example 10, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25.8
- f_number: not given
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Imaging lens, imaging device and information
device". It has 7 elements and 2 aspheric surfaces. The focal length is 25.8 mm, with a half field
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
| 1 | -24.638 | 1 | 1.8467 / 23.78 | element 1 |
| 2 | -56.773 | 0.1 | air |  |
| 3 | 23.646 | 1.99 | 1.883 / 40.8 | element 2 |
| 4 | -51.2484 | 0.1 | air |  |
| 5 | infinity | 5.06 | air | stop |
| 6 | -11.21 | 0.8 | 1.7174 / 29.5 | element 3 |
| 7 | 22.009 | 3.26 | 1.883 / 40.8 | element 4 |
| 8 | -14.557 | 3.69 | air |  |
| 9 | -24.916 | 1.1 | 1.85135 / 40.1 | element 5, asphere |
| 10 | -34.428 | 2.35 | air |  |
| 11 | -32.004 | 3.41 | 1.83481 / 42.72 | element 6 |
| 12 | -13.2031 | 4.2 | air |  |
| 13 | -9.0181 | 1.2 | 1.68893 / 31.16 | element 7, asphere |
| 14 | -21.6262 | 6.5 | air |  |
| 15 | infinity | 1.3 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.675863 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 9 | 2.33367 | -1.0755E-04 | -4.8804E-07 | -4.1467E-09 | -1.1084E-12 | -2.7718E-13 |
| 13 | -0.45715 | 1.0513E-04 | 3.1308E-08 | 1.3567E-09 | -4.6189E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.8 | mm | 0.103 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The field is the one the patent names for the invention as a whole, not next to the table.
- The space after surface 8, 12 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
