# Miniature camera lens, 5 elements, 3.18 mm, f/2.6

- lens: US8724238B2/embodiment-1
- source: US8724238B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.18
- f_number: 2.6
- half_field_deg: 32.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Monofocal optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.18 mm at f/2.6, with a
half field of 32.9 degrees.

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
- Half field: 32.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.088 | air | stop |
| 2 | 1.299 | 0.568 | 1.544 / 55.9 | element 1, asphere |
| 3 | -13.642 | 0.089 | air | asphere |
| 4 | -17.323 | 0.25 | 1.65 / 21.4 | element 2, asphere |
| 5 | 4.097 | 0.257 | air | asphere |
| 6 | -2.335 | 0.542 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.719 | 0.163 | air | asphere |
| 8 | -0.592 | 0.256 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.775 | 0.395 | air | asphere |
| 10 | -0.992 | 0.43 | 1.535 / 56.3 | element 5, asphere |
| 11 | -13.736 | 0.4 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.197 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.007047 | -2.2453E-02 | 1.1095E-01 | -6.3936E-01 | 9.8832E-01 | -6.1037E-01 | -1.6699E+00 | 0 |
| 3 | -1 | -2.6083E-01 | -3.8393E-02 | -4.3291E-01 | -4.383E-01 | 1.2908E+00 | -1.2066E+00 | 0 |
| 4 | -1 | -5.1336E-01 | 4.0704E-01 | -1.4142E+00 | 1.4933E+00 | 4.0778E-01 | -4.7902E-01 | 0 |
| 5 | 0.54626 | -3.454E-01 | 3.1495E-01 | -6.6282E-01 | 1.1271E-01 | 1.1102E+00 | -9.8384E-01 | 0 |
| 6 | 2.495 | -2.3916E-01 | 2.7084E-01 | 1.589E-01 | -5.6087E-01 | -1.2634E+00 | 3.319E+00 | -2.4223E+00 |
| 7 | -0.48961 | 7.2839E-01 | -1.6983E-01 | 1.6416E-01 | 3.8698E-01 | -2.87E-01 | 2.2753E-01 | -1.8756E-02 |
| 8 | -2.1535 | 7.5921E-01 | -8.6759E-01 | 7.864E-01 | -6.2655E-01 | 2.2195E-01 | 1.9136E-01 | -1.9645E-01 |
| 9 | -1.8928 | 3.9005E-01 | -2.744E-01 | 1.8812E-01 | 4.676E-02 | -8.4179E-02 | -4.6181E-02 | 3.4305E-02 |
| 10 | -2.6868 | -4.5202E-02 | 1.0374E-01 | -8.706E-02 | 4.6668E-02 | 2.3573E-02 | -3.1052E-02 | 7.4959E-03 |
| 11 | -1 | -4.8247E-02 | 4.4971E-02 | -3.9045E-02 | 1.405E-02 | -1.5029E-03 | -5.4187E-04 | 1.4501E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.18 | mm | 0.0127 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.21 | mm | 0.0177 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.08 | mm | 0.0406 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.71 | mm | 0.0137 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.7 | mm | 0.0696 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.03 | mm | 0.0162 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element4` (calculated -8.62691): meniscus element, radii printed to 3
  decimals only (table gives -8.63, printed -8.70).
