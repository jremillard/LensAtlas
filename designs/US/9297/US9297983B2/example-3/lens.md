# Camera lens, 7 elements, 24.9 mm

- lens: US9297983B2/example-3
- source: US9297983B2
- example: Example 3, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.9
- f_number: not given
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Imaging lens, imaging device and information
device". It has 7 elements and 2 aspheric surfaces. The focal length is 24.9 mm, with a half field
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
| 1 | -39.623 | 0.8 | 1.6727 / 32.17 | element 1 |
| 2 | 15.353 | 0.1 | air |  |
| 3 | 13.473 | 2.22 | 1.85135 / 40.1 | element 2, asphere |
| 4 | -101.479 | 0.1 | air |  |
| 5 | infinity | 4.2 | air | stop |
| 6 | 56.606 | 3.05 | 1.883 / 40.8 | element 3 |
| 7 | -9.77 | 0.8 | 1.6398 / 34.57 | element 4 |
| 8 | 880.538 | 4.98 | air |  |
| 9 | -15.02 | 0.8 | 1.64769 / 33.84 | element 5 |
| 10 | 18.672 | 4.94 | 1.8514 / 40.1 | element 6 |
| 11 | -15.542 | 0.8 | air | asphere |
| 12 | -14.554 | 1 | 1.6889 / 31.16 | element 7 |
| 13 | -55.7805 | 11.12 | air |  |
| 14 | infinity | 1.3 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.520817 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.7723 | -3.6748E-05 | -3.4508E-07 | -5.0037E-11 | -3.4626E-11 | 0 | 0 | 0 |
| 11 | 0.88307 | 9.9594E-05 | -1.683E-07 | 2.4692E-08 | -4.8304E-10 | 5.0103E-12 | -7.8821E-15 | -3.1039E-16 |

| surface | A18 |
|---|---|
| 3 | 0 |
| 11 | 2.24E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.9 | mm | 0.0996 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The field is the one the patent names for the invention as a whole, not next to the table.
- The space after surface 8, 11 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
