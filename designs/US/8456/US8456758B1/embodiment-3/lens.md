# Miniature camera lens, 5 elements, 4.3 mm, f/2.46

- lens: US8456758B1/embodiment-3
- source: US8456758B1
- example: Embodiment 3, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.3
- f_number: 2.46
- half_field_deg: 33.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 4.3 mm at f/2.46, with a half field
of 33.3 degrees.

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
- Half field: 33.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.253 | air | stop |
| 2 | 1.48949 | 0.569 | 1.544 / 55.9 | element 1, asphere |
| 3 | 11.2401 | 0.077 | air | asphere |
| 4 | 4.8151 | 0.248 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.87213 | 0.272 | air | asphere |
| 6 | 7.9779 | 0.32 | 1.544 / 55.9 | element 3, asphere |
| 7 | -5.2681 | 0.416 | air | asphere |
| 8 | -0.86385 | 0.271 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.10848 | 0.168 | air | asphere |
| 10 | 2.07878 | 0.841 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.58958 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.701 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.0661957 | 1.20139E-03 | 1.62367E-02 | -9.75371E-02 | 1.89099E-01 | -1.78283E-01 | 1.9572E-02 | 0 |
| 3 | 14.3813 | -9.04028E-02 | 1.10983E-01 | -1.26997E-01 | -7.3957E-03 | 4.98353E-03 | -1.24324E-02 | 0 |
| 4 | -27.5884 | -2.37046E-01 | 4.70672E-01 | -4.85834E-01 | 1.84921E-01 | -7.23794E-03 | 1.55376E-02 | 0 |
| 5 | -9.42344 | -8.79515E-02 | 3.63708E-01 | -3.49852E-01 | 1.84294E-01 | -1.95664E-03 | -1.19316E-02 | 0 |
| 6 | 13.7553 | -7.21557E-02 | -1.18544E-01 | 2.31766E-01 | -1.4451E-02 | -2.77393E-01 | 3.4627E-01 | -1.54658E-01 |
| 7 | -100 | -1.0825E-02 | -1.20923E-01 | 1.74457E-01 | -3.35362E-02 | 8.49447E-04 | 2.25726E-05 | 0 |
| 8 | -3.27343 | 1.29543E-01 | -4.14515E-01 | 4.56314E-01 | -1.53044E-01 | 1.04449E-02 | -8.72405E-03 | 1.02847E-03 |
| 9 | -0.611864 | 1.80987E-01 | -1.2845E-01 | 4.2693E-02 | 6.0471E-02 | -7.77789E-03 | -2.04224E-02 | 5.33899E-03 |
| 10 | -20.5626 | -1.64719E-01 | 5.33108E-02 | -1.18615E-02 | 1.63236E-03 | 5.37038E-04 | -1.67792E-04 | 0 |
| 11 | -10.8918 | -8.17154E-02 | 2.83519E-02 | -8.09382E-03 | 1.55298E-03 | -1.78897E-04 | 7.07618E-06 | 3.1523E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.3 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.09 | mm | 0.0247 | printed | TABLE-US-00008 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.95 | mm | 0.0396 | printed | TABLE-US-00008 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.88 | mm | 0.047 | printed | TABLE-US-00008 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -10.78 | mm | 0.0862 | printed | TABLE-US-00008 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -31.49 | mm | 0.252 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
