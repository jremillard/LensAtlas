# Camera lens, 4 elements, 2.24 mm

- lens: US6980369B2/table-10
- source: US6980369B2
- example: Table 10, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.24
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nidec Copal Corporation from the patent "Zoom lens". It has 4 elements and 3
aspheric surfaces. The focal length is 2.24 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.5 | 1.5 | 1.50914 / 56.4 | element 1 |
| 2 | 3.087 | 2 | air | asphere |
| 3 | 23.126 | 5 | 1.50914 / 56.4 | element 2 |
| 4 | 10.029 | 0.23 | air |  |
| 5 | infinity | 4.825 | air | stop |
| 6 | infinity | 0.15 | air |  |
| 7 | 5.664 | 1.5 | 1.5168 / 64.2 | element 3 |
| 8 | -5.664 | 0 | air |  |
| 9 | infinity | 0.85 | air |  |
| 10 | infinity | 0 | air |  |
| 11 | 7.233 | 1.35 | 1.50914 / 56.4 | element 4, asphere |
| 12 | -9.541 | 1.791 | air | asphere |
| 13 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.991997 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 5.249683E-04 | -1.770215E-04 | 1.40082E-05 | -1.039591E-06 | -5.994064E-08 |
| 11 | 0 | 3.3896E-04 | 3.1822E-05 | 1.9647E-06 | 1.6626E-07 | 0 |
| 12 | 0 | 6.45457E-03 | -2.41503E-03 | 4.58197E-04 | 7E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.24 | mm | 0.00896 | printed | lens table of Table 10 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.051 | printed | lens table of Table 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 5, 9, 12 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
