# Miniature camera lens, 4 elements, 2.11 mm, f/2.15

- lens: US8508863B2/embodiment-7
- source: US8508863B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.11
- f_number: 2.15
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens system". It has 4
elements and 8 aspheric surfaces. The focal length is 2.11 mm at f/2.15, with a half field of 37.5
degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.003 | air | stop |
| 2 | 2.25474 | 0.608 | 1.544 / 55.9 | element 1, asphere |
| 3 | -4.033 | 0.224 | air | asphere |
| 4 | -2.93604 | 0.257 | 1.64 / 23.3 | element 2, asphere |
| 5 | 10.3093 | 0.171 | air | asphere |
| 6 | -2.74315 | 0.729 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.76245 | 0.05 | air | asphere |
| 8 | 0.82146 | 0.345 | 1.64 / 23.3 | element 4, asphere |
| 9 | 0.5071 | 0.6 | air | asphere |
| 10 | infinity | 0.21 | 1.516 / 64.1 |  |
| 11 | infinity | 0.355 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -6.18906E-02 | -1.10117E-01 | 2.90118E-01 | -1.16965E+00 | 0 | 0 | 0 |
| 3 | 1 | -2.69016E-01 | -2.12778E-01 | 3.75035E-01 | -7.47006E-01 | 0 | 0 | 0 |
| 4 | 1 | -7.32224E-01 | 1.99377E-01 | 3.33787E-02 | -2.60534E-01 | 3.65807E-01 | 0 | 0 |
| 5 | -56.7407 | -3.7136E-01 | 3.47303E-01 | -2.31666E-01 | -8.55759E-02 | 7.95842E-02 | 0 | 0 |
| 6 | -5.20512 | 4.29941E-01 | -1.96446E+00 | 5.87768E+00 | -1.174E+01 | 1.39559E+01 | -9.15118E+00 | 2.51867E+00 |
| 7 | -2.81477 | -2.23265E-01 | 4.92228E-02 | 8.74707E-02 | -9.28397E-02 | -9.45564E-03 | 2.84498E-02 | 0 |
| 8 | -2.83324 | -2.22591E-01 | 7.90267E-02 | -4.93118E-03 | -1.15466E-02 | -1.66726E-02 | 2.3704E-02 | -7.53843E-03 |
| 9 | -2.68254 | -1.82116E-01 | 7.88176E-02 | 6.59884E-03 | -5.47656E-02 | 4.27195E-02 | -1.41052E-02 | 1.71068E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.11 | mm | 0.00844 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.75 | mm | 0.022 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.54 | mm | 0.0283 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.72 | mm | 0.0138 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.62 | mm | 0.029 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
