# Wide-angle lens, 5 elements, 2.278 mm

- lens: US7961408B2/table-3
- source: US7961408B2
- example: Table 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.278
- f_number: not given
- half_field_deg: 75
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Create Electronic Optical Co., Ltd. from the patent "Five-lens image lens
system". It has 5 elements and 4 aspheric surfaces. The focal length is 2.278 mm, with a half field
of 75 degrees.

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
- Half field: 75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.571 | 0.5 | 1.543 / 55.5 | element 1, asphere |
| 2 | 1.861 | 0.717 | air | asphere |
| 3 | 9.888 | 1.741 | 1.607 / 27 | element 2, asphere |
| 4 | 3.463 | 0.177 | air | asphere |
| 5 | 6.38 | 1.954 | 1.744 / 44.9 | element 3, stop |
| 6 | -2.663 | 0.196 | air |  |
| 7 | 4.453 | 2.37 | 1.696 / 55.4 | element 4 |
| 8 | -2.4 | 0.7 | 1.846 / 23.8 | element 5 |
| 9 | -498.956 | 0.84 | air |  |
| 10 | infinity | 0.3 | 1.517 / 64.1 |  |
| 11 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 330.27761 | 6.34E-03 | -3.4E-04 |
| 2 | 0.71282 | -5.19E-03 | 0 |
| 3 | -181.15144 | -7.71E-03 | -6.06E-03 |
| 4 | 4.10321 | -2.015E-02 | -1.99E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.278 | mm | 0.00911 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
