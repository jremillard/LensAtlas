# Camera lens, 5 elements, 1.306 mm

- lens: US7502180B2/example-1
- source: US7502180B2
- example: Example 1, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.306
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Imaging Corp. from the patent "Image-formation optical system and imaging
system using the same". It has 5 elements and 2 aspheric surfaces. The focal length is 1.306 mm.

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
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.56 | 1 | 1.883 / 40.8 | element 1 |
| 2 | 2.2 | 2.77 | air |  |
| 3 | -4.464 | 4 | 1.92286 / 18.9 | element 2 |
| 4 | -5.057 | 2.74 | air |  |
| 5 | infinity | 0.82 | air | stop |
| 6 | 7.864 | 3.15 | 1.58313 / 59.38 | element 3 |
| 7 | -2.86 | 1 | 1.92286 / 18.9 | element 4 |
| 8 | -8.963 | 0.2 | air |  |
| 9 | 4.239 | 2.6 | 1.52542 / 55.78 | element 5, asphere |
| 10 | -5.934 | 0.2 | air | asphere |
| 11 | infinity | 2.5 | 1.54771 / 62.84 |  |
| 12 | infinity | 0.5 | air |  |
| 13 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 14 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -2.2388 | 4.24507E-03 | 1.48443E-03 | -1.29917E-04 | 1.19586E-05 |
| 10 | -3.791 | 2.57583E-03 | 4.2815E-03 | -1.08079E-03 | 2.25792E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.306 | mm | 0.006 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The field is the one the patent names for the invention as a whole, not next to the table.
