# Miniature camera lens, 4 elements, 2.71 mm, f/2.34

- lens: US8941933B2/embodiment-9
- source: US8941933B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.71
- f_number: 2.34
- half_field_deg: 32.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Image capturing system". It
has 4 elements and 8 aspheric surfaces. The focal length is 2.71 mm at f/2.34, with a half field of
32.9 degrees.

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
| 1 | infinity | -0.109 | air | stop |
| 2 | 1.361 | 0.673 | 1.542 / 62.9 | element 1, asphere |
| 3 | -14.468 | 0.382 | air | asphere |
| 4 | -2.294 | 0.357 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.294 | 0.03 | air | asphere |
| 6 | 2.87 | 0.604 | 1.583 / 30.2 | element 3, asphere |
| 7 | -1.226 | 0.162 | air | asphere |
| 8 | 1.612 | 0.394 | 1.535 / 55.7 | element 4, asphere |
| 9 | 0.711 | 0.5 | air | asphere |
| 10 | infinity | 0.2 | 1.517 / 64.2 |  |
| 11 | infinity | 0.205 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.052706 | -4.7995E-02 | 0 | -1.2201E-01 | 0 | 1.0114E-01 | 0 | -3.6847E-01 |
| 3 | -90 | -2.3114E-01 | 0 | -8.2158E-02 | 0 | -1.2578E-01 | 0 | -9.9374E-01 |
| 4 | -45.913 | -1.0948E+00 | 0 | 2.6055E+00 | 0 | -6.8607E+00 | 0 | 1.3086E+01 |
| 5 | 5.8056 | -6.8707E-01 | -4.1225E-02 | 4.3976E-01 | -3.9748E-02 | -4.4726E-01 | 6.8292E-02 | 6.681E-01 |
| 6 | -58.014 | 2.3045E-01 | 0 | -1.7833E+00 | 0 | 4.856E+00 | 0 | -8.9594E+00 |
| 7 | 0.14147 | 1.9771E-01 | 0 | 4.3586E-01 | 0 | -4.8286E-01 | 0 | 2.0134E-01 |
| 8 | -18.403 | -4.6877E-01 | 0 | 5.4753E-01 | 0 | -3.3425E-01 | 0 | 1.5791E-01 |
| 9 | -4.3997 | -2.9382E-01 | 0 | 2.8616E-01 | 0 | -1.9158E-01 | 0 | 8.1799E-02 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 2 | 0 | -5.9614E-01 | 0 | 8.7877E-01 | 0 | 0 |
| 3 | 0 | 3.3524E+00 | 0 | -2.5192E+00 | 0 | -1.139E+00 |
| 4 | 0 | -9.6817E+00 | 0 | -1.9788E-01 | 0 | 1.0924E+00 |
| 5 | 5.2531E-02 | -1.8848E-01 | -4.1212E-02 | -4.5826E-02 | -3.5238E-02 | 1.6612E-01 |
| 6 | 0 | 9.7597E+00 | 0 | -5.4832E+00 | 0 | 8.7063E-01 |
| 7 | 0 | -4.4078E-02 | 0 | 1.1437E-02 | 0 | 3.9541E-03 |
| 8 | 0 | -6.4405E-02 | 0 | 1.7864E-02 | 0 | -2.2196E-03 |
| 9 | 0 | -2.2211E-02 | 0 | 3.8461E-03 | 0 | -3.441E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.71 | mm | 0.0108 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.33 | mm | 0.0186 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -1.71 | mm | 0.0137 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.56 | mm | 0.0125 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.81 | mm | 0.0225 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
