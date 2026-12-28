# Miniature camera lens, 5 elements, 2.18 mm, f/2

- lens: US8780466B2/embodiment-7
- source: US8780466B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.18
- f_number: 2
- half_field_deg: 34.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing
system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.18 mm at f/2, with a half
field of 34.2 degrees.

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
- Half field: 34.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.134 | air | stop |
| 2 | 1.145 | 0.319 | 1.544 / 55.9 | element 1, asphere |
| 3 | 1.729 | 0.139 | air | asphere |
| 4 | 1.223 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 0.901 | 0.081 | air | asphere |
| 6 | 3.285 | 0.531 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.939 | 0.178 | air | asphere |
| 8 | -0.437 | 0.26 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.68 | 0.03 | air | asphere |
| 10 | 0.765 | 0.37 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.696 | 0.4 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.331 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.23906 | -1.4737E-02 | 6.7195E-01 | -1.7177E+00 | 3.2739E+00 | -6.0469E-01 | 8.5519E-02 | 0 |
| 3 | -24.164 | -8.6717E-02 | 3.0259E-01 | 9.3193E-01 | -5.886E+00 | 7.0353E+00 | -1.2268E-01 | 0 |
| 4 | -11.222 | -8.2336E-01 | -3.6871E-01 | 1.5142E+00 | -5.3035E+00 | -6.5276E+00 | 7.8495E-02 | 0 |
| 5 | -4.1454 | -7.8574E-01 | 3.9256E-01 | -3.3514E-01 | -1.3146E+00 | -2.5214E+00 | 5.5828E+00 | 0 |
| 6 | -41.354 | -2.0061E-01 | -4.4667E-01 | 5.9627E-02 | 1.3565E+00 | 1.2123E+00 | -1.7665E+00 | -1.8204E+00 |
| 7 | -0.015168 | -2.3709E-01 | 3.9371E-01 | -8.2754E-01 | 9.7923E-01 | 4.0437E+00 | -1.7106E+00 | 0 |
| 8 | -2.8153 | -4.4107E-01 | -5.5618E-01 | 1.8404E+00 | -9.3954E-01 | 1.7649E+00 | 2.5464E+00 | -4.5681E+00 |
| 9 | -0.82458 | 5.9236E-01 | -8.1462E-01 | 3.0593E-01 | 6.8584E-01 | 1.3902E-01 | -1.9794E-01 | 1.6963E-01 |
| 10 | -6.0177 | -5.1143E-01 | 9.9703E-02 | -1.2523E-01 | 1.6407E-02 | 1.1515E-01 | 1.7369E-01 | -1.4259E-01 |
| 11 | -4.4272 | -3.3904E-01 | 1.4687E-01 | -5.7906E-02 | 8.6452E-03 | 3.1662E-03 | 8.3679E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.18 | mm | 0.00872 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.22 | mm | 0.0418 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.56 | mm | 0.0605 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.4 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.27 | mm | 0.0262 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 15.98 | mm | 0.128 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
