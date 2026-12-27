# Miniature camera lens, 5 elements, 4.11 mm

- lens: US11662557B2/example-9
- source: US11662557B2
- example: Example 9, TABLE-US-00017 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.11
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging system".
It has 5 elements and 10 aspheric surfaces. The focal length is 4.11 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.3386 | 0.5495 | 1.633 / 20.4 | element 1, asphere |
| 2 | 2.3251 | 0.2848 | air | asphere |
| 3 | infinity | -0.0079 | air | stop in the patent, stop |
| 4 | 1.7089 | 0.6762 | 1.633 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 2.9241 | 0.7756 | air | 4 in the patent, asphere |
| 6 | -21.2083 | 0.5351 | 1.633 / 20.4 | 5 in the patent, element 3, asphere |
| 7 | -4.0342 | 0.6204 | air | 6 in the patent, asphere |
| 8 | -0.9956 | 0.7705 | 1.633 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | -1.4222 | 0.1419 | air | 8 in the patent, asphere |
| 10 | 3.5602 | 2 | 1.633 / 20.4 | 9 in the patent, element 5, asphere |
| 11 | -200 | 0.6669 | air | 10 in the patent, asphere |
| 12 | infinity | 0.252 | 1.517 / 64.2 | 11 in the patent |
| 13 | infinity | 0.7148 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -2.7763 | -1.8854E-02 | 1.7907E-02 | -8.1682E-03 | 2.2052E-03 | -3.24E-04 |
| 2 | -11.5633 | -1.8476E-02 | 3.5539E-03 | -8.7047E-05 | -3.0658E-04 | 3.587E-05 |
| 4 | -8.2953 | 1.0381E-01 | -1.5663E-01 | 1.5568E-01 | -1.1537E-01 | 5.6129E-02 |
| 5 | -0.2578 | -7.1605E-03 | -2.7545E-02 | 2.217E-02 | -2.4559E-02 | 1.6936E-02 |
| 6 | -31.9907 | -1.0258E-02 | -2.8397E-02 | 1.7199E-02 | -5.3161E-03 | -4.6221E-03 |
| 7 | 0 | -2.1013E-03 | -2.165E-02 | -2.2111E-03 | 1.9902E-02 | -2.0348E-02 |
| 8 | -1 | 1.1492E-01 | -1.0544E-01 | 6.707E-02 | -2.8736E-02 | 8.6246E-03 |
| 9 | -0.9098 | 7.8699E-02 | -3.3731E-02 | -8.8176E-03 | 1.7972E-02 | -9.3234E-03 |
| 10 | -1.0173 | 3.7312E-02 | -3.4777E-02 | 1.5622E-02 | -4.2561E-03 | 7.3022E-04 |
| 11 | 99 | 1.6513E-02 | -8.3794E-03 | 3.3351E-03 | -9.6682E-04 | 1.8004E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.11 | mm | 0.0164 | printed | TABLE-US-00017 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -15.28 | mm | 0.122 | printed | TABLE-US-00017 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.32 | mm | 0.0426 | printed | TABLE-US-00017 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.75 | mm | 0.062 | printed | TABLE-US-00017 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -17.51 | mm | 0.14 | printed | TABLE-US-00017 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.53 | mm | 0.0442 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
