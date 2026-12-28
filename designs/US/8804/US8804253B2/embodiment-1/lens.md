# Miniature camera lens, 5 elements, 3.74 mm, f/2.65

- lens: US8804253B2/embodiment-1
- source: US8804253B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.74
- f_number: 2.65
- half_field_deg: 36.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens system". It has 5
elements and 10 aspheric surfaces. The focal length is 3.74 mm at f/2.65, with a half field of 36.7
degrees.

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
- Half field: 36.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.69721 | 0.427 | 1.544 / 55.9 | element 1, asphere |
| 2 | 29.8507 | -0.027 | air | asphere |
| 3 | infinity | 0.077 | air | stop |
| 4 | -16.7304 | 0.265 | 1.65 / 21.4 | element 2, asphere |
| 5 | 10.8166 | 0.1 | air | asphere |
| 6 | 1.55973 | 0.265 | 1.65 / 21.4 | element 3, asphere |
| 7 | 1.36486 | 0.546 | air | asphere |
| 8 | 11.9332 | 0.488 | 1.544 / 55.9 | element 4, asphere |
| 9 | -15.753 | 0.526 | air | asphere |
| 10 | 2.2119 | 0.676 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.48152 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.262 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -4.1457 | -6.61851E-03 | -5.45783E-02 | -4.04862E-01 | 2.94448E-01 | 5.73447E-02 | -4.92705E-02 |
| 2 | -1 | -3.92179E-01 | 1.4463E-01 | 9.36894E-01 | -2.05906E+00 | 1.3167E+00 | -5.97188E-06 |
| 4 | 10 | 8.60813E-03 | 1.93965E-01 | 6.53166E-01 | -1.37878E+00 | 9.18112E-01 | 0 |
| 5 | -15 | 2.72277E-01 | -2.95912E-02 | 9.64733E-02 | -5.50176E-01 | 6.92881E-01 | 0 |
| 6 | -1 | -1.26486E-01 | 1.19529E-01 | -1.86002E-01 | 2.23857E-01 | -1.24657E-01 | 0 |
| 7 | -4.10763 | -4.7974E-03 | 6.03694E-02 | -7.42948E-02 | 2.62041E-02 | 1.00314E-01 | -8.72652E-02 |
| 8 | -1 | -4.57619E-02 | 2.76086E-02 | -5.89656E-02 | 6.81831E-02 | -4.82024E-02 | 1.29402E-02 |
| 9 | -10 | -1.08622E-01 | 6.86049E-02 | -2.23214E-02 | 6.67286E-03 | -1.06593E-03 | -3.30396E-04 |
| 10 | -1 | -2.33623E-01 | 1.37223E-02 | 2.0247E-02 | -3.69545E-03 | -1.19496E-04 | 3.04632E-05 |
| 11 | -1 | -1.96785E-01 | 5.8174E-02 | -1.68741E-02 | 3.35068E-03 | -4.00203E-04 | 2.1957E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.74 | mm | 0.015 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.29 | mm | 0.0263 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.07 | mm | 0.0806 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -36.2 | mm | 0.29 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 12.56 | mm | 0.1 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -12.24 | mm | 0.0979 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
