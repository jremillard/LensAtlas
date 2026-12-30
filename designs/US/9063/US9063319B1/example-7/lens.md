# Miniature camera lens, 6 elements, 5.18 mm, f/2.42

- lens: US9063319B1/example-7
- source: US9063319B1
- example: Example 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.18
- f_number: 2.42
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens
assembly, image capturing device and mobile terminal". It has 6 elements and 12 aspheric surfaces.
The focal length is 5.18 mm at f/2.42, with a half field of 37 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.42 (focal length divided by entrance pupil diameter).
- Half field: 37 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.332 | air | stop |
| 2 | 1.869 | 0.543 | 1.544 / 55.9 | element 1, asphere |
| 3 | 11.725 | 0.163 | air | asphere |
| 4 | 6.394 | 0.3 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.402 | 0.243 | air | asphere |
| 6 | 6.286 | 1.19 | 1.544 / 55.9 | element 3, asphere |
| 7 | -13.576 | 0.372 | air | asphere |
| 8 | -2.764 | 0.326 | 1.639 / 23.5 | element 4, asphere |
| 9 | -2.820 | 0.037 | air | asphere |
| 10 | 2.399 | 0.333 | 1.544 / 55.9 | element 5, asphere |
| 11 | 2.145 | 0.669 | air | asphere |
| 12 | 7.702 | 0.744 | 1.530 / 55.8 | element 6, asphere |
| 13 | 2.528 | 0.4 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.391 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.17814 | -7.5874E-03 | 3.4165E-02 | -6.4169E-02 | 6.6278E-02 | -3.0655E-02 | 4.1902E-03 | -1.9543E-12 |
| 3 | -1 | -4.4785E-02 | 9.6347E-02 | -1.2719E-01 | 1.1542E-01 | -6.0813E-02 | 1.1196E-02 | 4.8779E-13 |
| 4 | -60.307 | -1.1688E-01 | 1.8407E-01 | -1.8694E-01 | 1.3302E-01 | -6.4955E-02 | 1.4315E-02 | -1.6133E-13 |
| 5 | -17.938 | 1.213E-02 | 1.9892E-02 | 8.5426E-04 | -7.0745E-03 | 1.3495E-03 | 3.9423E-03 | 3.5336E-14 |
| 6 | -72.325 | -1.3549E-02 | 2.397E-02 | -9.0145E-02 | 1.6268E-01 | -1.6548E-01 | 8.9246E-02 | -1.86E-02 |
| 7 | -1E+00 | -2.9098E-02 | 5.0959E-02 | -9.5656E-02 | 9.4782E-02 | -5.3333E-02 | 1.6231E-02 | -1.9306E-03 |
| 8 | -0.038842 | 5.1554E-03 | 1.1284E-01 | -2.3066E-01 | 2.0018E-01 | -8.9692E-02 | 2.1119E-02 | -2.1274E-03 |
| 9 | -8.479 | 9.7773E-03 | -2.2563E-02 | -1.3344E-02 | 1.6404E-02 | -2.0323E-03 | -1.0314E-03 | 2.0691E-04 |
| 10 | -10 | 7.7844E-02 | -1.6414E-01 | 1.2811E-01 | -7.727E-02 | 3.0614E-02 | -6.8767E-03 | 6.5014E-04 |
| 11 | -9.9854 | 5.1195E-02 | -6.9843E-02 | 2.8163E-02 | -6.5026E-03 | 8.5803E-04 | -5.8931E-05 | 1.5213E-06 |
| 12 | -1.2882 | -1.252E-01 | 2.704E-02 | 2.0719E-04 | -9.0988E-04 | 1.5149E-04 | -1.0741E-05 | 2.9084E-07 |
| 13 | -2.05 | -1.0474E-01 | 3.2549E-02 | -8.3045E-03 | 1.4127E-03 | -1.4371E-04 | 7.9781E-06 | -1.8705E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.18 | mm | 0.0207 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Terms that a line break had cut in the text of the patent were added.
