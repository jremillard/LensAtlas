# Miniature camera lens, 5 elements, 3.11 mm, f/2.8

- lens: US8369027B2/embodiment-7
- source: US8369027B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.11
- f_number: 2.8
- half_field_deg: 36.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.11 mm at f/2.8, with a
half field of 36.2 degrees.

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
- Half field: 36.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.41272 | 0.457 | 1.544 / 55.9 | element 1, asphere |
| 2 | 29.3111 | 0.034 | air | asphere |
| 3 | infinity | 0.026 | air | stop |
| 4 | 3.1764 | 0.251 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.71821 | 0.428 | air | asphere |
| 6 | -3.7129 | 0.25 | 1.633 / 23.4 | element 3, asphere |
| 7 | 14.1457 | 0.07 | air | asphere |
| 8 | 9.4699 | 0.928 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.63079 | 0.196 | air | asphere |
| 10 | -2.00881 | 0.267 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.98233 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.442 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -7.68757 | 3.15647E-01 | -4.21722E-01 | 3.5138E-01 | 1.44995E-01 | -1.21066E+00 | 1.0231E+00 | -1.19752E-01 |
| 2 | -1 | -3.32685E-01 | 1.08713E+00 | -2.51829E+00 | 3.27843E+00 | -3.00849E+00 | 2.67001E+00 | -1.08741E+00 |
| 4 | -1 | -4.29022E-01 | 1.64055E+00 | -3.58456E+00 | 4.44987E+00 | 3.15951E-01 | -6.95011E+00 | 6.85884E+00 |
| 5 | -1.94488 | -1.2451E-01 | 3.63775E-01 | 9.86373E-01 | -3.97732E+00 | 4.79622E+00 | -4.58203E-01 | -2.73778E-01 |
| 6 | 16.5886 | -3.02003E-01 | -5.50238E-01 | 7.02581E-01 | 1.82041E+00 | -2.51988E+00 | 6.83241E-01 | 0 |
| 7 | -1 | -5.11159E-01 | 4.92177E-01 | -6.44266E-01 | 9.26992E-01 | -5.68541E-01 | 1.09519E-01 | 0 |
| 8 | -1 | -4.47338E-01 | 9.85229E-01 | -1.22259E+00 | 1.09616E+00 | -6.77275E-01 | 2.31537E-01 | -3.0672E-02 |
| 9 | -3.15705 | -3.23393E-01 | 4.36546E-01 | -4.225E-01 | 4.22465E-01 | -2.19041E-01 | 3.13952E-02 | 3.95393E-03 |
| 10 | -1 | -4.19233E-04 | 1.69346E-02 | 3.28201E-02 | -4.63797E-02 | 2.95397E-02 | -9.81841E-03 | 1.29579E-03 |
| 11 | -10.6468 | -1.54132E-01 | 1.15191E-01 | -6.86652E-02 | 2.59555E-02 | -5.37428E-03 | 4.5956E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.11 | mm | 0.0124 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.71 | mm | 0.0217 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.27 | mm | 0.0502 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.62 | mm | 0.037 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.12 | mm | 0.00896 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.2 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
