# Miniature camera lens, 5 elements, 2.93 mm, f/1.78

- lens: US8717687B2/embodiment-4
- source: US8717687B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.93
- f_number: 1.78
- half_field_deg: 36.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens assembly". It has
5 elements and 10 aspheric surfaces. The focal length is 2.93 mm at f/1.78, with a half field of
36.8 degrees.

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
- Half field: 36.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.165 | air | stop |
| 2 | 1.805 | 0.887 | 1.544 / 55.9 | element 1, asphere |
| 3 | -5.7867 | 0.099 | air | asphere |
| 4 | -14.6627 | 0.21 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.45305 | 0.119 | air | asphere |
| 6 | infinity | 0.07 | air |  |
| 7 | 2.9307 | 0.29 | 1.634 / 23.8 | element 3, asphere |
| 8 | 5.1693 | 0.273 | air | asphere |
| 9 | -4.7124 | 0.559 | 1.544 / 55.9 | element 4, asphere |
| 10 | -0.88657 | -0.2 | air | asphere |
| 11 | infinity | 0.441 | air |  |
| 12 | -7.3735 | 0.586 | 1.544 / 55.9 | element 5, asphere |
| 13 | 1.1784 | 0.45 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.179 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.760331 | -4.97905E-02 | 1.52398E-01 | -4.70927E-01 | 5.48027E-01 | -2.00051E-01 | -1.04085E-01 | 9.24008E-04 |
| 3 | -1 | -6.34052E-02 | -1.26478E-01 | 1.53661E-01 | -4.65583E-01 | 7.33617E-01 | -8.55951E-01 | 4.66939E-01 |
| 4 | -1 | -2.3653E-01 | 1.22811E-01 | -4.52776E-01 | 9.15628E-01 | -1.45927E+00 | 9.04509E-01 | 4.52739E-03 |
| 5 | -6.22006 | -1.59066E-01 | 2.37077E-01 | -3.19012E-01 | 1.96007E-01 | -6.62504E-02 | -5.88262E-02 | 5.31959E-02 |
| 7 | -59.6281 | 1.25657E-01 | -2.55785E-01 | 2.10353E-01 | -1.50363E-02 | -6.23602E-02 | -2.30061E-03 | 1.34713E-02 |
| 8 | -1 | -1.44714E-01 | 4.31428E-01 | -7.60826E-01 | 5.4266E-01 | -1.0761E-03 | -1.98166E-01 | 8.22001E-02 |
| 9 | -50 | -2.19967E-01 | 5.58424E-01 | -5.35349E-01 | 2.04949E-01 | -2.90737E-02 | -9.9606E-03 | 4.56337E-03 |
| 10 | -3.56199 | -1.86478E-01 | 2.27068E-01 | -2.25558E-02 | -3.84136E-02 | 5.35516E-03 | -8.41452E-05 | 9.76452E-04 |
| 12 | -1 | 4.38957E-02 | -9.22648E-02 | 5.21013E-02 | -1.29426E-02 | 2.98839E-03 | -1.08584E-03 | 1.72167E-04 |
| 13 | -5.84526 | -5.80981E-02 | 2.24591E-02 | -9.57564E-03 | 2.35092E-03 | -3.26519E-04 | 1.63193E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.93 | mm | 0.0117 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.64 | mm | 0.0211 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.27 | mm | 0.0262 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.16 | mm | 0.0813 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.91 | mm | 0.0153 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.82 | mm | 0.0146 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
