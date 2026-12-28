# Miniature camera lens, 2 elements, 2.43 mm, f/3

- lens: US8576496B2/embodiment-8
- source: US8576496B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.43
- f_number: 3
- half_field_deg: 34.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Imaging lens system". It has 2
elements and 4 aspheric surfaces. The focal length is 2.43 mm at f/3, with a half field of 34.8
degrees.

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
- Half field: 34.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.006 | air | stop |
| 2 | 2.458 | 0.796 | 1.544 / 55.9 | element 1, asphere |
| 3 | -1.639 | 0.721 | air | asphere |
| 4 | -74.627 | 0.72 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.877 | 0.3 | air | asphere |
| 6 | infinity | 0.2 | 1.517 / 64.2 |  |
| 7 | infinity | 0.323 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -12.797 | -3.2687E-01 | 3.5113E+00 | -2.9725E+01 | 8.2869E+01 | -4.4782E+01 | 0 |
| 3 | -0.43078 | -2.5238E-01 | -2.0167E-01 | -8.6482E-01 | 1.2902E+00 | -1.5103E+00 | 0 |
| 4 | -100 | -6.5439E-01 | -4.5406E-01 | 7.0484E+00 | -4.1735E+01 | 9.6632E+01 | -8.6371E+01 |
| 5 | -0.25348 | -3.6082E-01 | 2.4892E-01 | -2.1386E-01 | 1.366E-01 | -5.388E-02 | 8.7737E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.43 | mm | 0.00972 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.94 | mm | 0.0155 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.85 | mm | 0.0228 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
