# Miniature camera lens, 6 elements, 4.217 mm

- lens: US8208207B2/table-10
- source: US8208207B2
- example: Table 10, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.217
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Hoya Corporation from the patent "Zoom lens system". It has 6 elements
and 9 aspheric surfaces. The focal length is 4.217 mm.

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
| 1 | 600 | 0.65 | 1.75501 / 51.2 | element 1, asphere |
| 2 | 4.806 | 1.485 | air | asphere |
| 3 | 6.75 | 1.428 | 1.82115 / 24.1 | element 2, asphere |
| 4 | 11.216 | 13.68 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 4.513 | 1.646 | 1.59201 / 67 | element 3, asphere |
| 7 | -15.784 | 0.07 | air | asphere |
| 8 | 3.881 | 1.031 | 1.58313 / 59.5 | element 4, asphere |
| 9 | 7.454 | 0.5 | 2.001 / 29.1 | element 5 |
| 10 | 2.817 | 2.851 | air |  |
| 11 | 221.402 | 1.436 | 1.54358 / 55.7 | element 6, asphere |
| 12 | -10.303 | 2.424 | air | asphere |
| 13 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.51 | air |  |
| 15 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.589993 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 5.707E-04 | -1.525E-05 | 1.248E-08 | 2.667E-09 | 0 |
| 2 | 0 | -4.634E-04 | -2.122E-05 | 5.968E-06 | -3.274E-07 | 0 |
| 3 | 0 | -1.355E-03 | -4.641E-05 | 8.01E-06 | -2.566E-07 | 0 |
| 4 | 0 | -1.194E-03 | -3.615E-05 | 5.956E-06 | -2.016E-07 | 0 |
| 6 | 0 | -6.73E-04 | -2.225E-04 | 8.251E-06 | 0 | 0 |
| 7 | 0 | -1.562E-03 | 1.088E-04 | 0 | 0 | 0 |
| 8 | 0 | -2.957E-03 | 1.223E-04 | 9.61E-06 | 0 | 0 |
| 11 | 0 | 6.515E-04 | -1.064E-04 | 5.198E-06 | -2.419E-07 | 5.056E-09 |
| 12 | 0 | 1.279E-03 | -1.416E-04 | 5.339E-06 | -1.463E-07 | 2.063E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.217 | mm | 0.0169 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.59 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
