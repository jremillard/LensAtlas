# Miniature camera lens, 5 elements, 4.22 mm, f/2.45

- lens: US8736977B2/embodiment-1
- source: US8736977B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.22
- f_number: 2.45
- half_field_deg: 33.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 4.22 mm at f/2.45, with a
half field of 33.8 degrees.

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
- Half field: 33.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.151 | air | stop |
| 2 | 1.73211 | 0.675 | 1.544 / 55.9 | element 1, asphere |
| 3 | -7.0763 | 0.064 | air | asphere |
| 4 | -4.8658 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | -50 | 0.548 | air | asphere |
| 6 | -1.30097 | 0.252 | 1.64 / 23.3 | element 3, asphere |
| 7 | -1.68184 | 0.346 | air | asphere |
| 8 | -1.88126 | 0.661 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.43931 | 0.03 | air | asphere |
| 10 | 3.0505 | 0.985 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.51904 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.47 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.22153 | 2.76324E-02 | -3.57898E-02 | 5.8627E-02 | -6.91038E-02 | 0 | 0 | 0 |
| 3 | -79.2031 | -3.94179E-02 | -1.3399E-02 | -2.42132E-02 | -1.69745E-02 | 0 | 0 | 0 |
| 4 | -11.6048 | -5.41326E-03 | -4.53773E-03 | -2.50558E-02 | 0 | 0 | 0 | 0 |
| 5 | 1 | -3.63623E-02 | -1.22086E-02 | -3.97023E-02 | 0 | 0 | 0 | 0 |
| 6 | 0.3981 | -7.36565E-02 | 8.39436E-02 | 6.63067E-03 | 7.27529E-02 | 0 | 0 | 0 |
| 7 | -1.00584 | -1.20893E-03 | 3.18526E-02 | 1.01091E-02 | 2.67434E-02 | 0 | 0 | 0 |
| 8 | 1 | 2.28842E-01 | -1.99682E-01 | 1.2746E-01 | -4.83102E-02 | 8.54075E-03 | 0 | 0 |
| 9 | -0.846162 | 4.96668E-02 | -3.7366E-03 | 4.23821E-03 | -7.6929E-03 | 8.09703E-03 | -3.31197E-03 | 4.37923E-04 |
| 10 | -11.9762 | -1.18192E-01 | 6.04371E-02 | -1.42501E-02 | 1.76777E-03 | -1.01802E-04 | 1.2485E-06 | 0 |
| 11 | -5.92688 | -6.03296E-02 | 1.93083E-02 | -4.495E-03 | 6.14771E-04 | -4.00762E-05 | 7.19861E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.22 | mm | 0.0169 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.63 | mm | 0.021 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.44 | mm | 0.0675 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -12.1 | mm | 0.0968 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.37 | mm | 0.059 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.29 | mm | 0.0583 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
