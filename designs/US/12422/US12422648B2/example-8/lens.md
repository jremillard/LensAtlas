# Camera lens, 9 elements, 14.07 mm

- lens: US12422648B2/example-8
- source: US12422648B2
- example: Example 8, TABLE-US-00015 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.07
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It has 9
elements and 14 aspheric surfaces. The focal length is 14.07 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.113 | 1.5 | 1.5286 / 76.97 | element 1 |
| 2 | 9.256 | 4.915 | air |  |
| 3 | 60.075 | 1.555 | 1.5365 / 55.91 | element 2, asphere |
| 4 | 150 | 0.15 | air | asphere |
| 5 | 9.675 | 2.401 | 1.6142 / 25.6 | element 3, asphere |
| 6 | 8.274 | 1.948 | air | asphere |
| 7 | infinity | -0.127 | air | stop |
| 8 | 48.017 | 4.134 | 1.5365 / 55.91 | element 4, asphere |
| 9 | -14.6 | 0.15 | air | asphere |
| 10 | 16.7 | 3.7 | 1.7725 / 49.5 | element 5 |
| 11 | -23.826 | 0.15 | air |  |
| 12 | -119.359 | 1.494 | 1.6397 / 23.53 | element 6, asphere |
| 13 | 9.649 | 1.301 | air | asphere |
| 14 | 40.728 | 4.191 | 1.5443 / 55.9 | element 7, asphere |
| 15 | -19.941 | 1.877 | air | asphere |
| 16 | 15.62 | 2.102 | 1.5365 / 55.91 | element 8, asphere |
| 17 | 9.345 | 0.682 | air | asphere |
| 18 | 15.374 | 2 | 1.5365 / 55.91 | element 9, asphere |
| 19 | 11.379 | 1 | air | asphere |
| 20 | infinity | 1.1 | 1.5168 / 64.17 |  |
| 21 | infinity | 2.167 | air |  |
| 22 | infinity | 1.1 | 1.5168 / 64.17 |  |
| 23 | infinity | 0.016 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 7.1437E-04 | -2.0842E-05 | 1.6031E-07 | -1.718E-10 | 0 | 0 |
| 4 | 0 | 1.0001E-03 | -3.7579E-05 | 6.0728E-07 | -2.0351E-09 | 0 | 0 |
| 5 | 0 | -5.973E-04 | -4.8929E-06 | 3.0177E-07 | 1.5933E-09 | 0 | 0 |
| 6 | 0 | -1.2065E-03 | 2.6722E-05 | -6.5204E-07 | 1.7565E-08 | 0 | 0 |
| 8 | 0 | -4.6442E-05 | 1.307E-06 | 0 | 0 | 0 | 0 |
| 9 | 0 | 2.0741E-04 | -4.4866E-06 | 5.836E-08 | -2.765E-09 | 0 | 0 |
| 12 | 0 | -1.4936E-04 | 3.8731E-07 | -9.6241E-08 | 8.8747E-10 | 0 | 0 |
| 13 | 0 | -4.549E-04 | 7.4718E-06 | -9.4522E-08 | -1.1131E-09 | 0 | 0 |
| 14 | 0 | -2.7797E-05 | 2.3356E-06 | 2.7937E-07 | -5.7738E-09 | 2.3E-12 | 0 |
| 15 | 0 | -5.2475E-04 | 2.3729E-05 | -4.0579E-07 | 7.8094E-09 | -7.57E-11 | 0 |
| 16 | 0 | -1.7388E-03 | 1.6308E-05 | 1.9461E-07 | -1.0301E-08 | 9.71E-11 | 0 |
| 17 | 0 | -1.985E-03 | 1.9144E-05 | -3.7658E-08 | -1.7159E-09 | 1.12E-11 | 0 |
| 18 | 0 | -2.2531E-03 | 4.7094E-05 | -4.3057E-07 | 1.4452E-09 | 1.29E-12 | -1.07E-14 |
| 19 | 0 | -2.1247E-03 | 5.2025E-05 | -8.7394E-07 | 9.0587E-09 | -5.21E-11 | 1.19E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.07 | mm | 0.0563 | printed | TABLE-US-00015 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 5.383 | mm | 0.0215 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Image height 10.75 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
