# Miniature camera lens, 5 elements, 2.18 mm, f/2.1

- lens: US8605368B2/embodiment-8
- source: US8605368B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.18
- f_number: 2.1
- half_field_deg: 40.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical
system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.18 mm at f/2.1, with a
half field of 40.2 degrees.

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
- Half field: 40.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.144 | air | stop |
| 2 | 0.965787 | 0.326 | 1.544 / 55.9 | element 1, asphere |
| 3 | 4.961452 | 0.167 | air | asphere |
| 4 | -2.166106 | 0.163 | 1.634 / 23.8 | element 2, asphere |
| 5 | -62.743544 | 0.054 | air | asphere |
| 6 | 2.298268 | 0.222 | 1.544 / 55.9 | element 3, asphere |
| 7 | 4.951807 | 0.251 | air | asphere |
| 8 | -1.688394 | 0.476 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.496978 | 0.066 | air | asphere |
| 10 | 3.648117 | 0.271 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.519046 | 0.36 | air | asphere |
| 12 | infinity | 0.145 | 1.517 / 64.2 |  |
| 13 | infinity | 0.369 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.207251 | 6.13699E-02 | 2.86124E-01 | -1.69523E+00 | 8.40476E+00 | -1.73669E+01 | -6.11284E+00 |
| 3 | -1 | 9.25144E-02 | -7.84402E-01 | 2.93828E+00 | -1.40005E+01 | 7.80583E+00 | -2.44214E+01 |
| 4 | -24.7849 | 3.05431E-01 | -8.00284E-01 | -1.60644E+00 | -3.16885E+00 | -2.85301E+00 | -9.47477E+00 |
| 5 | 20 | 5.39768E-01 | -2.15247E-01 | -1.00727E-01 | -4.91047E-01 | -4.39649E+00 | 1.86141E+01 |
| 6 | -43.7315 | -1.67592E-01 | -2.22128E-01 | -8.16566E-01 | 4.57345E+00 | -2.85999E+00 | -1.73259E+00 |
| 7 | -1 | -2.4097E-01 | -1.12061E-01 | -2.82276E-01 | -4.77197E-01 | -6.28703E-02 | 3.62427E+00 |
| 8 | -1 | 1.18162E-01 | -1.80113E-02 | 1.05923E-01 | -9.01401E-01 | -5.38317E-01 | 1.77197E+00 |
| 9 | -4.01297 | -6.30629E-01 | 1.3248E+00 | -2.19701E+00 | 2.61826E+00 | -1.28437E+00 | 9.73221E-02 |
| 10 | -5.54448 | -4.37007E-01 | 4.40519E-02 | 1.97481E-01 | -1.60832E-01 | 8.26401E-02 | -2.00482E-02 |
| 11 | -5.96461 | -2.73998E-01 | 1.65988E-01 | -1.00128E-01 | 3.60458E-02 | -8.52712E-03 | 1.11965E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.18 | mm | 0.00872 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.14 | mm | 0.0171 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.54 | mm | 0.0283 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.66 | mm | 0.0613 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.13 | mm | 0.00904 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.15 | mm | 0.0092 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
