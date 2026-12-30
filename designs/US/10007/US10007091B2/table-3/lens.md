# Miniature camera lens, 6 elements, 4.488 mm, f/2.04

- lens: US10007091B2/table-3
- source: US10007091B2
- example: Table 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.488
- f_number: 2.04
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AO ETHER OPTRONICS (SHENZHEN) LIMITED from the patent "Lens assembly". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.488 mm at f/2.04.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.04 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.310658 | air | stop |
| 2 | 2.141276 | 0.517963 | 1.666 / 55.066 | element 1, asphere |
| 3 | 9.453879 | 0.082276 | air | asphere |
| 4 | 9.635950 | 0.219644 | 1.640 / 23.527 | element 2, asphere |
| 5 | 4.098793 | 0.386119 | air | asphere |
| 6 | -104.008867 | 0.846604 | 1.544 / 56.094 | element 3, asphere |
| 7 | -6.219849 | 0.21005 | air | asphere |
| 8 | -3.933085 | 0.299798 | 1.640 / 23.527 | element 4, asphere |
| 9 | -7.918380 | 0.174335 | air | asphere |
| 10 | -20.026908 | 0.781276 | 1.535 / 55.711 | element 5, asphere |
| 11 | -1.714473 | 0.552967 | air | asphere |
| 12 | -3.493090 | 0.534878 | 1.535 / 55.711 | element 6, asphere |
| 13 | 2.761380 | 0.2 | air | asphere |
| 14 | infinity | 0.145 | 1.517 / 64.167 | filter or cover glass |
| 15 | infinity | 0.729133 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.88533 | 1.3661E-02 | 6.513E-03 | -2.61E-03 | -1.5E-04 | 2.641E-03 | -1.2E-03 |
| 3 | 12.97105 | -3.308E-02 | 1.9936E-02 | 2.4113E-02 | -5.161E-02 | 3.9746E-02 | -1.227E-02 |
| 4 | 31.42672 | -9.237E-02 | 1.05661E-01 | -4.578E-02 | -2.34E-02 | 4.0717E-02 | -1.54E-02 |
| 5 | -2.99452 | -5.007E-02 | 7.7926E-02 | -5.807E-02 | 3.2998E-02 | -1.632E-02 | 7.215E-03 |
| 6 | -2244.44 | -3.609E-02 | -4.357E-02 | 2.1462E-02 | 3.1592E-02 | -5.974E-02 | 2.5855E-02 |
| 7 | -52.776 | -5.057E-02 | -4.078E-02 | 5.783E-03 | 5.959E-03 | -4.13E-03 | 8.12E-04 |
| 8 | 6.85058 | 3.421E-02 | -1.0758E-01 | 7.5422E-02 | -3.084E-02 | 8.827E-03 | -1.32E-03 |
| 9 | 0 | -6.08E-03 | -5.152E-02 | 3.5071E-02 | -8.96E-03 | -1.4E-04 | 3.8E-04 |
| 10 | 78.61808 | -4.853E-02 | 3.439E-03 | -7.9E-06 | 1.21E-04 | -7.4E-04 | 2.34E-04 |
| 11 | -0.68733 | 4.488E-02 | -1.698E-02 | 1.1015E-02 | -2.78E-03 | 3.2E-04 | -1.6E-05 |
| 12 | 0 | -2.691E-02 | 9.054E-03 | -5.1E-04 | -2.3E-05 | 2.1E-06 | 2.75E-08 |
| 13 | -11.5165 | -3.092E-02 | 6.713E-03 | -1.16E-03 | 1.19E-04 | -7.1E-06 | 1.9E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.488 | mm | 0.018 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
