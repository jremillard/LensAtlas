# Miniature camera lens, 5 elements, 2.77 mm, f/2

- lens: US8675289B2/embodiment-4
- source: US8675289B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.77
- f_number: 2
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.77 mm at f/2, with a half
field of 38.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.173 | air | stop |
| 2 | 1.33578 | 0.443 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.5775 | 0.178 | air | asphere |
| 4 | 3.3513 | 0.24 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.99703 | 0.128 | air | asphere |
| 6 | -19.3798 | 0.427 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.22169 | 0.296 | air | asphere |
| 8 | -0.58216 | 0.24 | 1.65 / 21.4 | element 4, asphere |
| 9 | -0.79422 | 0.12 | air | asphere |
| 10 | 1.72377 | 0.778 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.16204 | 0.5 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.144376 | -7.51255E-03 | 1.25625E-01 | -4.63802E-01 | 9.75174E-01 | -1.10184E+00 | 8.55184E-02 | 0 |
| 3 | 5.91588 | -1.8307E-01 | 5.22366E-03 | -1.25585E-01 | -4.22194E-01 | 2.45857E-02 | -1.22676E-01 | 0 |
| 4 | -4.77168 | -5.60681E-01 | 4.04828E-01 | -1.53669E+00 | 1.26396E+00 | -4.66058E-02 | 7.84948E-02 | 0 |
| 5 | -7.61112 | -3.22446E-01 | 2.7594E-01 | -4.4566E-01 | 1.24513E-01 | -3.73841E-02 | 1.5283E-02 | 0 |
| 6 | -1 | -1.60129E-01 | -1.33515E-02 | 5.97104E-01 | -2.72228E-01 | -1.70491E+00 | 2.94968E+00 | -1.818E+00 |
| 7 | 0.562445 | 3.71743E-02 | -5.65742E-02 | 1.35128E-01 | 7.7578E-01 | -5.24138E-01 | -2.83862E-05 | 0 |
| 8 | -2.55532 | 7.31245E-02 | -7.43673E-01 | 1.40888E+00 | -1.2317E+00 | 2.11793E-01 | 4.02431E-01 | -4.23905E-01 |
| 9 | -0.719354 | 4.13822E-01 | -3.6169E-01 | 1.10034E-01 | 2.14659E-01 | -1.13449E-01 | -1.43991E-01 | 1.21197E-01 |
| 10 | -20.5612 | -2.43761E-01 | 9.78274E-02 | -4.8365E-02 | 1.2488E-02 | 5.67496E-03 | -4.56969E-04 | -6.50514E-04 |
| 11 | -7.08121 | -9.2946E-02 | 4.16771E-02 | -1.94221E-02 | 5.59743E-03 | -1.03565E-03 | 9.88464E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.77 | mm | 0.0111 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.66 | mm | 0.0293 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.18 | mm | 0.0654 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.38 | mm | 0.019 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.05 | mm | 0.0484 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -12.8 | mm | 0.102 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
