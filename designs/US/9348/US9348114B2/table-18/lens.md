# Miniature camera lens, 6 elements, 5.449 mm, f/2

- lens: US9348114B2/table-18
- source: US9348114B2
- example: Table 18, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.449
- f_number: 2
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO.LTD. from the patent "Optical
image capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 5.449 mm at
f/2, with a half field of 35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.92125 | 0.594779 | 1.62 / 23.4 | element 1, asphere |
| 2 | 3.14139 | 0.264793 | air | asphere |
| 3 | 3.12069 | 1.292847 | 1.65 / 21.4 | element 2, asphere |
| 4 | 2.32332 | 0.05 | air | asphere |
| 5 | 2.06015 | 1.143668 | 1.565 / 58 | element 3, asphere |
| 6 | 8.47702 | 0.232515 | air | asphere |
| 7 | infinity | 0.75983 | air | stop |
| 8 | -2.50421 | 1.249002 | 1.565 / 58 | element 4, asphere |
| 9 | -2.30677 | 0.052221 | air | asphere |
| 10 | 8.7492 | 3.168022 | 1.565 / 58 | element 5, asphere |
| 11 | -2.69049 | 0.796837 | air | asphere |
| 12 | -2.4952 | 0.623473 | 1.598 / 24.2 | element 6, asphere |
| 13 | 8.13021 | 0.4 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.216837 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 1.229912 | 9.47584E-04 | 1.32606E-04 | -1.17385E-05 | 1.4929E-06 | 0 | 0 |
| 2 | -0.935603 | -4.74843E-03 | 3.1298E-04 | 6.33686E-06 | -3.96797E-07 | 0 | 0 |
| 3 | -0.281174 | -9.28351E-03 | -4.03349E-04 | 9.9905E-05 | -5.81518E-06 | 0 | 0 |
| 4 | 0.748358 | -1.01795E-02 | 6.12311E-03 | -1.36814E-03 | 4.75179E-04 | 0 | 0 |
| 5 | 0.38721 | -9.08098E-03 | 8.34784E-03 | -1.61918E-03 | 5.30822E-04 | 0 | 0 |
| 6 | 9.096448 | -8.08641E-04 | -3.60987E-03 | 1.88208E-03 | -3.89135E-04 | 0 | 0 |
| 8 | 2.891954 | -5.42238E-03 | -2.46295E-03 | 1.55039E-03 | -1.10744E-03 | 0 | 0 |
| 9 | 0.478021 | 2.27062E-03 | -1.19506E-03 | 5.57724E-04 | -7.90749E-05 | 0 | 0 |
| 10 | -14.966262 | 3.10177E-03 | -7.7816E-05 | 8.12453E-06 | 3.16165E-07 | -5.20137E-08 | 4.70848E-10 |
| 11 | -1.659539 | 2.60101E-03 | -5.44835E-04 | 6.06587E-05 | 2.16201E-06 | -6.43083E-08 | -1.55462E-08 |
| 12 | -0.545137 | 8.02598E-04 | 1.02317E-03 | 6.377E-06 | -2.22939E-06 | -1.16622E-07 | 1.13321E-08 |
| 13 | -3.078285 | -8.44328E-03 | 3.13125E-04 | -1.05629E-05 | -2.28519E-07 | 7.86726E-09 | 3.82266E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.4488 | mm | 0.0218 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -16.063 | mm | 0.129 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -38.721 | mm | 0.31 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.526 | mm | 0.0362 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 15.769 | mm | 0.126 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.047 | mm | 0.0324 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.122 | mm | 0.025 | printed | TABLE-US-00018 or the text next to it |
| ih | image height of the chief ray, magnitude | 35 deg | 3.8153 | mm | 0.0763 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, aspheric terms.
- **Doubtful value** `ih` (calculated 3.91299): printed HOI 3.8153 is f tan 35; the real chief ray
  reaches 3.913, which is the printed distortion of 2.55 %.
