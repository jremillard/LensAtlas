# Miniature camera lens, 5 elements, 4.71 mm, f/3.5

- lens: US8743478B2/table-7
- source: US8743478B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.71
- f_number: 3.5
- half_field_deg: 28
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens for image pickup". It
has 5 elements and 10 aspheric surfaces. The focal length is 4.71 mm at f/3.5, with a half field of
28 degrees.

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
- Half field: 28.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.614961 | 0.575 | 1.544 / 55.9 | element 1, asphere |
| 2 | -75.802175 | 0.082 | air | asphere |
| 3 | infinity | 0.115 | air | stop |
| 4 | -41.465666 | 0.3 | 1.634 / 23.8 | element 2, asphere |
| 5 | 2.622202 | 0.189 | air | asphere |
| 6 | -12.279317 | 0.755 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.761231 | 0.333 | air | asphere |
| 8 | 11.494253 | 0.353 | 1.607 / 26.6 | element 4, asphere |
| 9 | -52.356021 | 0.596 | air | asphere |
| 10 | -4.528541 | 0.94 | 1.535 / 56.3 | element 5, asphere |
| 11 | 3.292141 | 0.4 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.384 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.377232 | -5.2287E-03 | 6.96863E-03 | -2.65604E-02 | 4.52653E-02 | -3.33437E-02 | 0 | 0 |
| 2 | 20 | -1.75425E-02 | 1.17248E-02 | 4.20783E-02 | -1.18182E-01 | 7.28858E-02 | 0 | 0 |
| 4 | -20 | -1.21265E-01 | 1.55859E-01 | -1.90005E-01 | 3.92269E-01 | -4.44021E-01 | 0 | 0 |
| 5 | 2.8342 | -1.29426E-01 | 9.41042E-02 | 7.51996E-03 | -3.64954E-02 | 3.07005E-01 | 0 | 0 |
| 6 | 9.93468 | -9.55645E-02 | -1.99603E-01 | 5.27565E-01 | -1.18794E+00 | 1.43618E+00 | 0 | 0 |
| 7 | -3.43499 | -1.11705E-01 | -4.64337E-02 | 5.15033E-02 | -9.8753E-03 | 2.62131E-03 | 0 | 0 |
| 8 | -19.9975 | -4.79359E-02 | -4.82513E-02 | 8.3336E-02 | -1.77482E-02 | -1.07602E-02 | 2.96551E-03 | 0 |
| 9 | -19.768 | -3.18944E-02 | -3.06928E-02 | 7.70559E-02 | -4.24349E-02 | 1.21395E-02 | -2.39441E-03 | 0 |
| 10 | -18.3019 | -2.08847E-01 | 3.31188E-02 | 1.41605E-02 | -3.43286E-03 | -4.42682E-03 | -1.1033E-03 | 8.47509E-04 |
| 11 | -15.3251 | -8.6077E-02 | 2.54167E-02 | -6.30106E-03 | 7.08448E-04 | 2.17917E-05 | -2.35145E-05 | 2.64648E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.71 | mm | 0.0188 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.91 | mm | 0.0233 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.88 | mm | 0.031 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.37 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 15.55 | mm | 0.124 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.42 | mm | 0.0274 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
