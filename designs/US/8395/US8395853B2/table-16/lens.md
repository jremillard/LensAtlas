# Miniature camera lens, 5 elements, 2.94 mm, f/3

- lens: US8395853B2/table-16
- source: US8395853B2
- example: Table 16, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.94
- f_number: 3
- half_field_deg: 37.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Image pick-up optical system". It
has 5 elements and 10 aspheric surfaces. The focal length is 2.94 mm at f/3, with a half field of
37.8 degrees.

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
- Half field: 37.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.049762 | 0.326 | 1.535 / 56.3 | element 1, asphere |
| 2 | 1.010999 | 1.06 | air | asphere |
| 3 | infinity | 0.128 | air | stop |
| 4 | 23.346058 | 0.629 | 1.633 / 23.4 | element 2, asphere |
| 5 | -4.812962 | 0.07 | air | asphere |
| 6 | 2.864002 | 1.004 | 1.678 / 55.2 | element 3, asphere |
| 7 | -1.882019 | 0.117 | air | asphere |
| 8 | -1.688805 | 0.398 | 1.633 / 23.4 | element 4, asphere |
| 9 | 5.116719 | 0.696 | air | asphere |
| 10 | 2.485744 | 0.8 | 1.53 / 55.8 | element 5, asphere |
| 11 | 57.804779 | 1.5 | air | asphere |
| 12 | infinity | 0.3 | 1.516 / 64.1 |  |
| 13 | infinity | 0.3 | air |  |
| 14 | infinity | 0.4 | 1.516 / 64.1 |  |
| 15 | infinity | 0.459 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.206969 | 3.91374E-03 | -7.35595E-03 | -2.543E-03 | 1.11018E-03 | 0 |
| 2 | -1.23829 | 1.57716E-01 | -8.54424E-03 | 1.78758E-01 | -2.57209E-01 | 1.30021E-01 |
| 4 | 0 | 2.42298E-02 | 2.38927E-02 | -4.48059E-02 | 2.81921E-02 | 0 |
| 5 | -10.9684 | -6.34729E-03 | 3.75036E-03 | 5.47458E-03 | 2.91167E-03 | 0 |
| 6 | -0.333613 | 1.34847E-03 | -1.74429E-04 | -2.14729E-03 | 0 | 0 |
| 7 | -0.310628 | -1.82845E-03 | 4.09629E-03 | -3.10081E-05 | 2.32027E-04 | 0 |
| 8 | -1.21806 | 4.87072E-03 | -5.55107E-04 | 2.47541E-03 | 9.81562E-04 | 0 |
| 9 | 5.34119 | 1.3628E-03 | 1.66484E-02 | -1.53711E-03 | 8.68611E-04 | 0 |
| 10 | -4.97037 | 2.74505E-02 | -2.49321E-03 | 6.00684E-04 | -1.35884E-04 | 0 |
| 11 | -1 | 4.89116E-02 | 2.06213E-03 | -8.6964E-04 | -1.06119E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.94 | mm | 0.0118 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.36 | mm | 0.0509 | printed | TABLE-US-00016 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.83 | mm | 0.0146 | printed | TABLE-US-00016 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.96 | mm | 0.0157 | printed | TABLE-US-00016 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.88 | mm | 0.039 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
