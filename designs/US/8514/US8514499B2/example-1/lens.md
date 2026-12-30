# Miniature camera lens, 6 elements, 5.04 mm, f/2.08

- lens: US8514499B2/example-1
- source: US8514499B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.04
- f_number: 2.08
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 5.04 mm at f/2.08, with a
half field of 37.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.08 (focal length divided by entrance pupil diameter).
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.3 | air | stop |
| 2 | 2.273520 | 0.793 | 1.544 / 55.9 | element 1, asphere |
| 3 | 26.975700 | 0.107 | air | asphere |
| 4 | 6.187900 | 0.25 | 1.640 / 23.3 | element 2, asphere |
| 5 | 2.900840 | 0.471 | air | asphere |
| 6 | 36.998700 | 0.727 | 1.544 / 55.9 | element 3, asphere |
| 7 | -8.173300 | 0.565 | air | asphere |
| 8 | -0.993390 | 0.267 | 1.640 / 23.3 | element 4, asphere |
| 9 | -1.377070 | 0.05 | air | asphere |
| 10 | 6.107200 | 0.75 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.513930 | 0.265 | air | asphere |
| 12 | -9.153500 | 0.449 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.600860 | 0 | air | asphere |
| 14 | infinity | 0.7 | air |  |
| 15 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass |
| 16 | infinity | 0.818 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.16318 | -9.2374E-04 | -7.10043E-03 | 1.23156E-02 | -1.55706E-02 | 8.5079E-03 | -2.27208E-03 |
| 3 | -1 | -4.70902E-02 | 4.98349E-02 | -1.61791E-02 | -2.93442E-02 | 2.3427E-02 | -5.46318E-03 |
| 4 | -49.2878 | -9.20451E-02 | 1.36569E-01 | -7.89929E-02 | -2.55422E-03 | 1.90111E-02 | -4.96023E-03 |
| 5 | -11.817 | -3.68393E-02 | 8.61941E-02 | -5.33325E-02 | 9.85458E-03 | 3.73897E-03 | -1.01823E-03 |
| 6 | -1 | -6.13928E-02 | 1.57614E-03 | -1.20789E-02 | 9.16038E-03 | -4.79202E-03 | -1.24296E-04 |
| 7 | -1 | -3.84187E-02 | -1.23875E-02 | -1.19347E-03 | 1.41105E-03 | 1.09611E-04 | -2.69876E-04 |
| 8 | -1.6904 | 1.1783E-01 | -1.82575E-01 | 1.27286E-01 | -5.81879E-02 | 1.67284E-02 | -2.0798E-03 |
| 9 | -0.633449 | 8.50613E-02 | -5.65013E-02 | 3.41485E-02 | -1.47911E-02 | 3.88805E-03 | -3.57253E-04 |
| 10 | -50 | -8.66474E-02 | 4.18113E-02 | -1.39313E-02 | 1.98771E-03 | -1.41318E-04 | 4.68519E-06 |
| 11 | -6.14059 | -3.72231E-02 | 5.0344E-03 | 6.94401E-03 | -3.36735E-03 | 5.86587E-04 | -3.75902E-05 |
| 12 | -11.744 | -2.78714E-02 | 7.74407E-03 | -7.71374E-04 | 7.21453E-06 | 4.17697E-06 | -2.26577E-07 |
| 13 | -8.74572 | -2.8716E-02 | 5.73404E-03 | -9.00821E-04 | 8.28672E-05 | -4.0513E-06 | 8.1158E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.04 | mm | 0.0202 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
