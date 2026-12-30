# Miniature camera lens, 5 elements, 4.15 mm, f/1.26

- lens: US10921559B2/table-4
- source: US10921559B2
- example: Table 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.15
- f_number: 1.26
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Camera lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 4.15 mm at f/1.26.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 632 from surface 1.
- Stop: 0.475 behind surface 1, as printed in the patent.
- F-number 1.26 (focal length divided by entrance pupil diameter).
- Field: image heights up to 3.93.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.8793 | 0.7528 | 1.85 / 40.6 | element 1, asphere |
| 2 | 5.1725 | 0.7239 | air | asphere |
| 3 | 28.0156 | 0.6288 | 1.53 / 55.8 | element 2, asphere |
| 4 | 19.6095 | 0.2131 | air | asphere |
| 5 | 6.2628 | 0.4633 | 1.53 / 55.8 | element 3, asphere |
| 6 | 4.6294 | 0.2964 | air | asphere |
| 7 | 3.1745 | 1.1541 | 1.53 / 55.8 | element 4, asphere |
| 8 | -2.1395 | 0.4782 | air | asphere |
| 9 | -1.7330 | 0.4 | 1.53 / 55.8 | element 5, asphere |
| 10 | 10.2770 | 0.1702 | air | asphere |
| 11 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 12 | infinity | 0.52 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.4491 | 6.5189E-03 | 3.1475E-03 | -1.7389E-03 | 1.3535E-04 | 1.1388E-04 | -2.6022E-06 | -9.2316E-06 | 0 | 0 |
| 2 | 0 | 3.3538E-03 | -7.6042E-03 | 5.4054E-03 | -2.1681E-03 | 2.0824E-04 | 0 | 0 | 0 | 0 |
| 3 | 0 | -3.1686E-03 | -4.9523E-02 | 5.929E-02 | -5.0635E-02 | 2.4109E-02 | -6.0651E-03 | 5.8357E-04 | 0 | 0 |
| 4 | 24.8144 | -3.0532E-02 | 1.5141E-02 | -1.9576E-02 | 1.0466E-02 | -4.137E-03 | 9.1558E-04 | -8.444E-05 | 0 | 0 |
| 5 | 0 | -8.9103E-02 | 8.1498E-02 | -5.8791E-02 | 2.4212E-02 | -5.8475E-03 | 5.6344E-04 | 0 | 0 | 0 |
| 6 | 0 | -1.0768E-01 | 6.9169E-03 | 6.0429E-02 | -6.8698E-02 | 3.7333E-02 | -1.1544E-02 | 2.0262E-03 | -1.8421E-04 | 6.7776E-06 |
| 7 | 0 | -1.0115E-01 | 5.0621E-02 | -3.3714E-02 | 1.4123E-02 | -3.8113E-03 | 5.8188E-04 | -3.7362E-05 | 0 | 0 |
| 8 | -0.3875 | 1.8898E-02 | -2.7259E-03 | 5.9233E-05 | 7.7954E-05 | 1.5994E-05 | -3.0056E-06 | 0 | 0 | 0 |
| 9 | -0.934 | 1.8593E-02 | 1.0344E-03 | -5.1294E-05 | -1.2232E-05 | 7.818E-07 | 0 | 0 | 0 | 0 |
| 10 | 0 | -7.1029E-03 | 2.3984E-03 | -7.5319E-04 | 8.8979E-05 | -4.8672E-06 | 1.0435E-07 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.15 | mm | 0.0613 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals, so the focal length that follows from the table
  (4.096 mm) can differ a little from the printed one.
