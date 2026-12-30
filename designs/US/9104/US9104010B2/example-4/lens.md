# Camera lens, 7 elements, 18.34 mm

- lens: US9104010B2/example-4
- source: US9104010B2
- example: Example 4, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.34
- f_number: not given
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Imaging lens, imaging apparatus, and
information device". It has 7 elements and 2 aspheric surfaces. The focal length is 18.34 mm, with a
half field of 35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 35.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50 | 0.8 | 1.48749 / 70.45 | element 1 |
| 2 | 12.233 | 2.72 | air | asphere |
| 3 | -24.379 | 0.8 | 1.62588 / 35.74 | element 2 |
| 4 | 77.306 | 0.2 | air |  |
| 5 | 16.097 | 0.8 | 1.80518 / 25.46 | element 3 |
| 6 | 9.256 | 2.39 | 1.883 / 40.8 | element 4 |
| 7 | -37.72 | 1.51 | air |  |
| 8 | infinity | 1 | air | stop |
| 9 | 14.655 | 2.44 | 1.883 / 40.8 | element 5 |
| 10 | -9.325 | 0.8 | 1.68893 / 31.16 | element 6 |
| 11 | 12.454 | 1.59 | air |  |
| 12 | -13.674 | 1.2 | 1.8208 / 42.71 | element 7 |
| 13 | -15.035 | 13.084 | air | asphere |
| 14 | infinity | 1.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.500388 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 2 | 2.13028 | 9.86836E-05 | 4.88682E-08 | -9.74939E-08 | 0 | -1.1186E-10 |
| 13 | -2.63168 | 1.86803E-04 | 0 | 3.76968E-06 | 1.35267E-07 | -1.07927E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.34 | mm | 0.0734 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The field is the one the patent names for the invention as a whole, not next to the table.
