# Miniature camera lens, 5 elements, 4.71 mm, f/2.5

- lens: US8456757B2/table-4
- source: US8456757B2
- example: Table 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.71
- f_number: 2.5
- half_field_deg: 31.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 4.71 mm at f/2.5, with a
half field of 31.3 degrees.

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
- Half field: 31.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.60071 | 0.639 | 1.544 / 55.9 | element 1, asphere |
| 2 | 7.258 | 0.094 | air | asphere |
| 3 | infinity | 0.068 | air | stop |
| 4 | -2.76794 | 0.27 | 1.634 / 23.8 | element 2, asphere |
| 5 | -17.9623 | 0.046 | air | asphere |
| 6 | 1.16535 | 0.327 | 1.544 / 55.9 | element 3, asphere |
| 7 | 1.2407 | 0.937 | air | asphere |
| 8 | -5.3106 | 0.801 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.13811 | 0.387 | air | asphere |
| 10 | -1.15802 | 0.33 | 1.544 / 55.9 | element 5, asphere |
| 11 | -10.7296 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.484 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.900023 | 9.78877E-03 | -7.66527E-03 | -1.6534E-02 | 1.58617E-02 | -3.53858E-02 | 1.38294E-02 |
| 2 | -67.5424 | -6.73365E-02 | -7.53313E-02 | 1.21066E-01 | -5.75439E-02 | -1.08275E-02 | 1.09016E-02 |
| 4 | -42.8943 | 1.0568E-01 | -9.14044E-02 | 1.92684E-01 | -1.58917E-01 | 8.01543E-02 | -1.51031E-02 |
| 5 | -1 | 2.46695E-01 | -3.38592E-02 | 3.95777E-02 | 6.49619E-03 | 3.23828E-03 | 5.90004E-08 |
| 6 | -6.10502 | 1.05143E-01 | -1.4854E-01 | 7.79783E-02 | -1.60768E-02 | 0 | 0 |
| 7 | -4.29462 | 6.76585E-02 | -5.72895E-02 | -1.11928E-02 | 3.63719E-02 | -1.70218E-02 | 2.18399E-03 |
| 8 | 2.18281 | -6.28606E-02 | 3.21617E-02 | 1.23837E-02 | -1.07833E-02 | 1.87855E-03 | 2.85031E-05 |
| 9 | -0.840932 | 7.77123E-02 | -2.54203E-02 | 3.04279E-02 | -8.71589E-03 | 6.96299E-05 | 1.53274E-04 |
| 10 | -2.28476 | 9.97465E-02 | -3.51022E-02 | 6.53121E-03 | -6.56417E-04 | 4.42306E-05 | -2.97078E-06 |
| 11 | -1 | 2.15187E-02 | -1.65993E-02 | 3.40106E-03 | -3.05098E-04 | -1.97414E-05 | 4.39164E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.71 | mm | 0.0188 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.63 | mm | 0.029 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.2 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 13.94 | mm | 0.112 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.49 | mm | 0.0199 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.41 | mm | 0.0193 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
