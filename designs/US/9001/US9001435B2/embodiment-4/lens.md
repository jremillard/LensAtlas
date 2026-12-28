# Miniature camera lens, 5 elements, 3.92 mm, f/2.1

- lens: US9001435B2/embodiment-4
- source: US9001435B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.92
- f_number: 2.1
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.92 mm at f/2.1, with a
half field of 37 degrees.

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
- Half field: 37.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.354 | air | stop |
| 2 | 1.393 | 0.574 | 1.556 / 55.9 | element 1, asphere |
| 3 | 321.703 | 0.045 | air | asphere |
| 4 | -128.604 | 0.23 | 1.634 / 23.8 | element 2, asphere |
| 5 | 3.547 | 0.468 | air | asphere |
| 6 | -5.332 | 0.329 | 1.634 / 23.8 | element 3, asphere |
| 7 | -5.678 | 0.471 | air | asphere |
| 8 | 14.868 | 0.26 | 1.634 / 23.8 | element 4, asphere |
| 9 | 5.2 | 0.141 | air | asphere |
| 10 | 2.137 | 1.04 | 1.556 / 55.9 | element 5, asphere |
| 11 | 1.781 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.232 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.197 | -2.3246E-02 | 1.2137E-01 | -3.6172E-01 | 5.4659E-01 | -3.9891E-01 | 8.9051E-02 | 0 |
| 3 | -1 | 1.7994E-02 | -2.6445E-01 | 1.1647E+00 | -2.26E+00 | 2.009E+00 | -6.6266E-01 | 0 |
| 4 | 5 | -2.6907E-02 | -6.2364E-02 | 7.7351E-01 | -1.8364E+00 | 1.8783E+00 | -6.4958E-01 | 0 |
| 5 | -5.1609 | -4.4871E-03 | 1.029E-01 | -4.3482E-02 | 4.8845E-02 | -1.9781E-01 | 3.8757E-01 | 0 |
| 6 | -26.501 | -1.6675E-01 | -2.9804E-01 | -1.3662E-01 | 3.1758E+00 | -8.7042E+00 | 1.0106E+01 | -4.1666E+00 |
| 7 | -10.431 | -1.1719E-01 | -5.6586E-02 | -8.5469E-01 | 3.0549E+00 | -4.5312E+00 | 3.2958E+00 | -9.1176E-01 |
| 8 | -0.99994 | 3.7309E-01 | -7.99E-01 | 8.3584E-01 | -6.2887E-01 | 2.6887E-01 | -5.457E-02 | 3.6907E-03 |
| 9 | -25.253 | 1.5589E-01 | -2.4427E-01 | 1.3546E-01 | -5.9006E-02 | 2.0687E-02 | -4.1561E-03 | 3.2418E-04 |
| 10 | -2.4136 | -3.7668E-01 | 2.5482E-01 | -1.0146E-01 | 2.6058E-02 | -4.1768E-03 | 3.768E-04 | -1.456E-05 |
| 11 | -2.8276 | -1.9313E-01 | 1.1174E-01 | -5.4508E-02 | 1.757E-02 | -3.3654E-03 | 3.4198E-04 | -1.4104E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.92 | mm | 0.0157 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.51 | mm | 0.0201 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.44 | mm | 0.0435 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -218.67 | mm | 1.75 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -12.75 | mm | 0.102 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 444.96 | mm | 3.56 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element5` (calculated 438.254): nearly powerless 5th element (printed
  444.96, calc 438), too sensitive to the rounded table values.
