# Camera lens, 4 elements, 1.334 mm

- lens: US8379314B2/table-8
- source: US8379314B2
- example: Table 8, TABLE-US-00008 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.334
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Minolta Opto, Inc. from the patent "Method for designing imaging lens, and
imaging lens". It has 4 elements and 4 aspheric surfaces. The focal length is 1.334 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.13 | air | stop |
| 2 | 1.7659 | 0.5489 | 1.5163 / 64.1 | element 1, asphere |
| 3 | 4.8482 | 0.2303 | air |  |
| 4 | 0.6601 | 0.1567 | 1.52568 / 53.8 | element 2, asphere |
| 5 | 0.8729 | 0.1566 | 1.5282 / 53.8 | element 3, asphere |
| 6 | 1.2872 | 0.1567 | 1.52568 / 53.8 | element 4, asphere |
| 7 | 2.4568 | 0.3148 | air |  |
| 8 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 9 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 7.2881E-03 | -7.7992E-01 | -1.6703E+00 | 4.3742E+00 | 2.5343E-01 | -1.2786E+01 |
| 4 | 0 | 1.2925E+00 | -2.8972E+00 | 7.9198E-01 | 2.9917E+00 | -3.2534E+00 | 5.5542E-01 |
| 5 | 0 | 0 | 0 | 0 | 0 | 0 | 3E+00 |
| 6 | 17.691 | -2.3983E+00 | 9.0173E+00 | -2.3407E+01 | -5.5225E+00 | 7.3214E+01 | -5.9302E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.334 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.262 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
