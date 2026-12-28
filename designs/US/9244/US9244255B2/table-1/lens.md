# Camera lens, 5 elements, 3.64 mm

- lens: US9244255B2/table-1
- source: US9244255B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.64
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by KINKO OPTICAL CO., LTD. from the patent "Miniature image pickup lens". It has 5
elements and 6 aspheric surfaces. The focal length is 3.64 mm.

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
| 1 | 18.5 | 1.85 | 1.54 / 56 | element 1, asphere |
| 2 | 3.3 | 3.48 | air | asphere |
| 3 | 29.9 | 5.19 | 1.62 / 26 | element 2, asphere |
| 4 | 46.9 | 0.41 | air | asphere |
| 5 | infinity | 1.01 | air | stop |
| 6 | 22.6 | 3.79 | 1.54 / 56 | element 3, asphere |
| 7 | -3.3 | 0.09 | air | asphere |
| 8 | 13 | 4.18 | 1.6 / 68 | element 4 |
| 9 | -5.9 | 0 | air |  |
| 10 | -5.9 | 2.01 | 1.92 / 19 | element 5 |
| 11 | 38.4 | 2 | air |  |
| 12 | infinity | 0.6 | air |  |
| 13 | infinity | 0.64 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.74E-04 | -1E-05 | 0 | 0 |
| 2 | -0.854613 | -2.5E-04 | -8E-06 | -4E-06 | 0 |
| 3 | -398.095496 | 4.8E-05 | -9.8E-05 | 6E-06 | 0 |
| 4 | 0 | 2.952E-03 | 1.623E-03 | -7.28E-04 | 1.5E-04 |
| 6 | 0 | -1.401E-03 | 4.47E-04 | 4E-06 | -3E-06 |
| 7 | -0.927943 | 3.3E-05 | -2.02E-04 | 4.1E-05 | -4E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.64 | mm | 0.0146 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.7 | mm | 0.0616 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 119.2 | mm | 0.954 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.7 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.4 | mm | 0.0592 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants,
  aspheric terms.
- The indices are printed to two decimals only, so the calculated focal lengths differ by up to 3
  percent from the printed ones and the paraxial focus lies short of the printed image distance. No
  index is printed for the filter CF.
- **Doubtful value** `f` (calculated 3.55997): printed 3.64, the table gives 3.56; indices rounded
  to 1.54, 1.62, 1.6, 1.92.
- **Doubtful value** `f_element1` (calculated -7.76945): printed -7.7 against -7.77 from the table.
- **Doubtful value** `f_element3` (calculated 5.62089): printed 5.7 against 5.62 from the table
  (rounded index).
- **Doubtful value** `f_element5` (calculated -5.44065): printed -5.3 against -5.44 from the table.
