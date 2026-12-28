# Miniature camera lens, 5 elements, 3.58 mm, f/2.44

- lens: US8922909B2/embodiment-5
- source: US8922909B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.58
- f_number: 2.44
- half_field_deg: 39.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.58 mm at f/2.44, with a
half field of 39.3 degrees.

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
- Half field: 39.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.135 | air | stop |
| 2 | 1.92 | 0.4 | 1.544 / 55.9 | element 1, asphere |
| 3 | 8.304 | 0.012 | air | asphere |
| 4 | 1.761 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.261 | 0.279 | air | asphere |
| 6 | 21.828 | 0.423 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.372 | 0.664 | air | asphere |
| 8 | -0.467 | 0.318 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.868 | 0.059 | air | asphere |
| 10 | 1.25 | 1.161 | 1.544 / 55.9 | element 5, asphere |
| 11 | 6.162 | 0.25 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.4 | air |  |
| 14 | infinity | 0.4 | 1.517 / 64.2 |  |
| 15 | infinity | 0.38 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.2073 | 2.4422E-03 | -3.3738E-02 | -2.3463E-02 | -1.2298E-01 | 2.6706E-01 | -2.871E-01 | 3.1835E-05 |
| 3 | 99 | 4.2679E-02 | -1.0949E-01 | -1.911E-01 | -2.0823E-01 | 3.5859E-01 | -2.1104E-01 | 3.3569E-05 |
| 4 | -9.2527 | 5.8938E-02 | -3.9721E-02 | -1.9504E-01 | -9.3475E-02 | -1.4695E-01 | 2.8033E-01 | 1.7263E-01 |
| 5 | -5.4246 | 6.9015E-02 | -9.8064E-02 | 3.5137E-01 | -1.2152E+00 | 1.4063E+00 | -6.6888E-01 | 1.1473E-01 |
| 6 | 99 | -9.3742E-02 | -6.7721E-02 | 4.7605E-02 | 1.1916E-01 | -7.4447E-03 | -1.2667E-02 | 2.5948E-02 |
| 7 | 1.3017 | -7.104E-02 | 5.8007E-02 | -2.6669E-01 | 3.73E-01 | 0 | 0 | 0 |
| 8 | -2.1426 | -2.4886E-01 | 2.1485E-01 | 2.6326E-03 | 8.861E-03 | 4.9003E-03 | 4.4013E-03 | -2.1303E-02 |
| 9 | -0.84275 | 1.2873E-01 | 3.5434E-03 | 2.67E-02 | -3.3857E-03 | -2.9769E-03 | -1.0091E-03 | 3.6516E-04 |
| 10 | -10.817 | -4.0235E-02 | 7.3124E-03 | 1.676E-03 | -3.7414E-03 | 1.4978E-03 | -2.3483E-04 | 1.3195E-05 |
| 11 | -3.2239 | -4.7833E-02 | 2.3226E-03 | 4.7641E-03 | -3.245E-03 | 9.0544E-04 | -1.2376E-04 | 6.8178E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.58 | mm | 0.0143 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.49 | mm | 0.0359 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.47 | mm | 0.0678 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.96 | mm | 0.0317 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.29 | mm | 0.0183 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.66 | mm | 0.0213 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
