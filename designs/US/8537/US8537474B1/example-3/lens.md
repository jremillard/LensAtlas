# Miniature camera lens, 3 elements, 3.13 mm, f/2.4

- lens: US8537474B1/example-3
- source: US8537474B1
- example: Example 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.13
- f_number: 2.4
- half_field_deg: 29.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens system". It has
3 elements and 6 aspheric surfaces. The focal length is 3.13 mm at f/2.4, with a half field of 29.2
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
- F-number 2.4 (focal length divided by entrance pupil diameter).
- Half field: 29.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.319 | 0.532 | 1.544 / 55.9 | element 1, asphere |
| 2 | 40.000 | 0 | air | asphere |
| 3 | infinity | 0.459 | air | stop |
| 4 | -1.249 | 0.574 | 1.640 / 23.3 | element 2, asphere |
| 5 | -1.835 | 0.487 | air | asphere |
| 6 | 1.388 | 0.491 | 1.535 / 56.3 | element 3, asphere |
| 7 | 1.182 | 0.5 | air | asphere |
| 8 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass |
| 9 | infinity | 0.427 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.21909 | -9.5164E-03 | -1.433E-01 | 3.1678E-01 | -6.2634E-01 | 0 | 0 |
| 2 | 50 | -1.2096E-01 | 5.9601E-02 | -7.6228E-01 | 7.3072E-01 | 0 | 0 |
| 4 | 0.13265 | -4.9637E-02 | 1.3914E-01 | 7.035E-01 | -2.0442E+00 | 2.0196E+00 | -5.3313E-01 |
| 5 | -6.4148 | -2.1854E-01 | 5.1289E-01 | -3.0467E-01 | 1.2823E-01 | 2.4972E-01 | -2.0392E-01 |
| 6 | -5.7788 | -2.0436E-01 | 1.3463E-01 | -5.9634E-02 | 1.3326E-02 | 1.4838E-03 | -7.9376E-04 |
| 7 | -4.5007 | -1.4367E-01 | 5.8812E-02 | -1.5766E-02 | -2.5177E-03 | 1.843E-03 | -1.8629E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.13 | mm | 0.0125 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
