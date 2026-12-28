# Miniature camera lens, 5 elements, 3.42 mm, f/2.54

- lens: US8514501B2/table-12
- source: US8514501B2
- example: Table 12, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.42
- f_number: 2.54
- half_field_deg: 32.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.42 mm at f/2.54, with a half field
of 32.4 degrees.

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
- Half field: 32.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.189 | air | stop |
| 2 | 1.16197 | 0.518 | 1.544 / 55.9 | element 1, asphere |
| 3 | 11.9617 | 0.121 | air | asphere |
| 4 | -3.4929 | 0.25 | 1.65 / 21.4 | element 2, asphere |
| 5 | -62.8931 | 0.3 | air | asphere |
| 6 | -35.9195 | 0.25 | 1.607 / 26.6 | element 3, asphere |
| 7 | 7.5506 | 0.17 | air | asphere |
| 8 | -4.1525 | 0.844 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.76137 | 0.185 | air | asphere |
| 10 | -4.8072 | 0.275 | 1.53 / 55.8 | element 5, asphere |
| 11 | 0.98598 | 0.6 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.356 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -5.96593 | 4.7964E-01 | -5.57487E-01 | 5.79544E-01 | 5.42462E-01 | -1.96152E+00 | 8.48315E-01 | 0 |
| 3 | 0.528409 | -6.94065E-02 | 7.43731E-02 | -6.67971E-01 | 1.54704E+00 | -3.5122E+00 | 1.37165E+00 | 0 |
| 4 | 1 | -4.65316E-03 | 1.98356E-01 | -1.21979E-01 | -2.14237E+00 | 5.09299E+00 | -5.13076E+00 | 0 |
| 5 | -1 | 1.51651E-02 | 3.53877E-01 | -7.91143E-01 | 1.49831E+00 | -2.69125E+00 | 2.57513E+00 | 0 |
| 6 | -10.7438 | -6.53438E-01 | 5.41681E-01 | -1.83619E+00 | 1.53323E+00 | -6.46067E-01 | 0 | 0 |
| 7 | -1 | -6.23049E-01 | 1.25E+00 | -3.62934E+00 | 7.33179E+00 | -9.43956E+00 | 7.25566E+00 | -2.27229E+00 |
| 8 | 0.664001 | -2.16103E-01 | 5.8543E-01 | -1.1594E+00 | 1.47629E+00 | -9.73173E-01 | 2.42983E-01 | 0 |
| 9 | -3.90091 | -2.91573E-01 | 3.59912E-01 | -3.83319E-01 | 2.65151E-01 | -7.53348E-02 | 0 | 0 |
| 10 | 0 | -2.47533E-01 | 1.08504E-01 | -2.39805E-02 | -2.78605E-02 | 2.72152E-02 | -5.80568E-03 | 0 |
| 11 | -8.51691 | -2.14656E-01 | 1.43688E-01 | -8.20848E-02 | 2.9605E-02 | -6.12379E-03 | 5.74411E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.42 | mm | 0.0137 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.33 | mm | 0.0186 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.7 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -10.25 | mm | 0.082 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.58 | mm | 0.0126 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.52 | mm | 0.0122 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
