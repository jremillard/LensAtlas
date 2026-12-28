# Miniature camera lens, 5 elements, 3.32 mm, f/3.1

- lens: US8514501B2/table-21
- source: US8514501B2
- example: Table 21, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.32
- f_number: 3.1
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.32 mm at f/3.1, with a half field
of 31.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.32235 | 0.503 | 1.535 / 56.3 | element 1, asphere |
| 2 | -5.4986 | -0.015 | air | asphere |
| 3 | infinity | 0.121 | air | stop |
| 4 | -2.50777 | 0.24 | 1.65 / 21.4 | element 2, asphere |
| 5 | -28.9687 | 0.358 | air | asphere |
| 6 | 17.9297 | 0.268 | 1.543 / 56.5 | element 3, asphere |
| 7 | 10.4183 | 0.288 | air | asphere |
| 8 | -1.93873 | 0.623 | 1.535 / 56.3 | element 4, asphere |
| 9 | -0.79278 | 0.176 | air | asphere |
| 10 | 46.0111 | 0.399 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.91831 | 0.5 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.299 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -8.21187 | 4.10007E-01 | -7.58918E-01 | 1.27441E+00 | -1.78036E+00 | 2.98998E-01 | 1.89325E-01 | 0 |
| 2 | -0.00000000000000088735 | -8.50794E-02 | 5.71827E-02 | -5.64226E-01 | 7.4142E-01 | -2.4912E+00 | 1.41639E+00 | 0 |
| 4 | -1.76278 | 6.02499E-02 | 3.37999E-01 | -6.14615E-01 | -1.87363E+00 | 5.14231E+00 | -4.51671E+00 | 0 |
| 5 | -30 | 4.09424E-02 | 2.60081E-01 | 5.92628E-02 | -2.29198E+00 | 2.9154E+00 | 0 | 0 |
| 6 | -30 | -5.93832E-01 | 9.72833E-01 | -4.41815E+00 | 1.05149E+01 | -9.84272E+00 | -1.14527E+00 | 0 |
| 7 | -9.87308 | -4.74823E-01 | 9.14061E-01 | -3.39494E+00 | 7.93534E+00 | -9.73312E+00 | 6.66143E+00 | -2.11102E+00 |
| 8 | -12.7617 | -2.98575E-01 | 3.92768E-01 | -1.22136E+00 | 1.57501E+00 | -3.97726E-01 | -1.69317E-01 | 0 |
| 9 | -3.91237 | -3.42089E-01 | 4.23702E-01 | -5.88868E-01 | 4.26746E-01 | -8.87733E-02 | -4.56303E-03 | 0 |
| 10 | -30 | -3.38213E-01 | 1.58602E-01 | -1.99819E-02 | -3.57046E-02 | 2.54819E-02 | 0 | 0 |
| 11 | -6.59885 | -2.17684E-01 | 1.5707E-01 | -8.90014E-02 | 3.06607E-02 | -6.0376E-03 | 5.18027E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.32 | mm | 0.0133 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.05 | mm | 0.0164 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.24 | mm | 0.0339 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -46.35 | mm | 0.371 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.11 | mm | 0.0169 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.76 | mm | 0.0141 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
