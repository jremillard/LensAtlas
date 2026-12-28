# Miniature camera lens, 7 elements, 4.22 mm, f/1.45

- lens: US10310227B2/embodiment-7
- source: US10310227B2
- example: Embodiment 7, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.22
- f_number: 1.45
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical
system, imaging apparatus and electronic device". It has 7 elements and 14 aspheric surfaces. The
focal length is 4.22 mm at f/1.45, with a half field of 38.5 degrees.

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
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.4 | air | stop |
| 2 | 2.123 | 0.598 | 1.545 / 56 | element 1, asphere |
| 3 | 5.106 | 0.03 | air | asphere |
| 4 | 2.597 | 0.23 | 1.66 / 20.4 | element 2, asphere |
| 5 | 1.676 | 0.16 | air | asphere |
| 6 | 2.529 | 0.597 | 1.544 / 55.9 | element 3, asphere |
| 7 | 23.939 | 0.359 | air | asphere |
| 8 | 19.422 | 0.28 | 1.66 / 20.4 | element 4, asphere |
| 9 | 28.878 | -0.15 | air | asphere |
| 10 | infinity | 0.532 | air |  |
| 11 | -4.31 | 0.458 | 1.544 / 55.9 | element 5, asphere |
| 12 | -1.911 | 0.05 | air | asphere |
| 13 | 5.677 | 0.398 | 1.66 / 20.4 | element 6, asphere |
| 14 | 3.526 | 0.397 | air | asphere |
| 15 | 4.166 | 0.32 | 1.544 / 55.9 | element 7, asphere |
| 16 | 1.442 | 0.15 | air | asphere |
| 17 | infinity | 0.21 | 1.517 / 64.2 |  |
| 18 | infinity | 0.624 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.0039375 | -5.1106E-04 | -9.4003E-03 | 1.6369E-03 | -2.1212E-03 | 3.0256E-05 | 0 | 0 |
| 3 | -46.348 | 5.6094E-02 | -8.0936E-02 | 4.8519E-02 | -1.6473E-02 | 1.9837E-03 | 0 | 0 |
| 4 | -0.93756 | -8.5483E-02 | 5.0256E-02 | -4.6751E-02 | 3.9952E-02 | -1.6662E-02 | 2.5021E-03 | 0 |
| 5 | -0.72043 | -1.3489E-01 | 1.1764E-01 | -8.8916E-02 | 4.4177E-02 | -1.077E-02 | 9.973E-04 | 0 |
| 6 | -15.599 | 7.9114E-02 | -8.1557E-02 | 9.1603E-02 | -8.0845E-02 | 3.9663E-02 | -7.4806E-03 | 0 |
| 7 | -1.4893 | -3.1653E-02 | 1.5753E-03 | -2.9039E-03 | -2.4411E-04 | -1.8758E-04 | 1.0607E-04 | 0 |
| 8 | -90 | -1.1296E-01 | 2.474E-02 | -1.0206E-01 | 1.348E-01 | -8.3328E-02 | 2.3937E-02 | -2.3326E-03 |
| 9 | -90 | -9.4351E-02 | 3.6894E-02 | -1.2805E-01 | 1.4056E-01 | -6.8158E-02 | 1.0638E-02 | 2.138E-03 |
| 11 | -19.979 | -4.4753E-02 | 3.7501E-01 | -1.0974E+00 | 1.6973E+00 | -1.6601E+00 | 1.019E+00 | -3.7678E-01 |
| 12 | -12.059 | -3.11E-02 | 7.4869E-02 | -2.343E-01 | 3.2495E-01 | -2.5975E-01 | 1.199E-01 | -3.0798E-02 |
| 13 | -13.565 | 8.0352E-02 | -2.8453E-01 | 3.1158E-01 | -2.5525E-01 | 1.537E-01 | -6.5995E-02 | 1.7961E-02 |
| 14 | -11.541 | -1.5578E-02 | -6.0648E-02 | 3.9206E-02 | -1.1695E-02 | 1.9127E-04 | 8.7239E-04 | -2.3116E-04 |
| 15 | -90 | -2.9342E-01 | 1.1975E-01 | -1.1313E-02 | -6.1699E-03 | 2.7665E-03 | -5.5689E-04 | 6.3637E-05 |
| 16 | -8.7835 | -1.7616E-01 | 9.3325E-02 | -3.3245E-02 | 8.7078E-03 | -1.6517E-03 | 2.1258E-04 | -1.7117E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | -6.3511E-04 | 0 |
| 11 | 7.5603E-02 | -6.2369E-03 |
| 12 | 4.0405E-03 | -2.0967E-04 |
| 13 | -2.6368E-03 | 1.5578E-04 |
| 14 | 2.4083E-05 | -9.1403E-07 |
| 15 | -3.957E-06 | 1.0311E-07 |
| 16 | 7.6341E-07 | -1.4211E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.22 | mm | 0.0169 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.23 | mm | 0.0498 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.95 | mm | 0.0636 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.15 | mm | 0.0412 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 88.83 | mm | 0.711 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.92 | mm | 0.0474 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -15.22 | mm | 0.122 | printed | TABLE-US-00024 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -4.23 | mm | 0.0338 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
