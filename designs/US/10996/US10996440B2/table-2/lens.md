# Miniature camera lens, 5 elements, 5.97 mm, f/2.67

- lens: US10996440B2/table-2
- source: US10996440B2
- example: Table 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.97
- f_number: 2.67
- half_field_deg: 25
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Camera lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 5.97 mm at f/2.67, with a half field
of 25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.5198 behind surface 1, as printed in the patent.
- F-number 2.67 (focal length divided by entrance pupil diameter).
- Half field: 25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4187 | 0.7662 | 1.55 / 56.1 | element 1, asphere |
| 2 | 16.0388 | 0.2424 | air | asphere |
| 3 | 9.6382 | 0.309 | 1.67 / 20.4 | element 2, asphere |
| 4 | 2.1846 | 0.4919 | air | asphere |
| 5 | 23.9954 | 0.34 | 1.55 / 56.1 | element 3, asphere |
| 6 | 16.2292 | 1.0172 | air | asphere |
| 7 | 37.3626 | 0.315 | 1.55 / 56.1 | element 4, asphere |
| 8 | 4.0112 | 0.2112 | air | asphere |
| 9 | -10.2820 | 0.8158 | 1.65 / 23.5 | element 5, asphere |
| 10 | -23.2262 | 0.0509 | air | asphere |
| 11 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 12 | infinity | 0.5605 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -3.1371 | 1.3601E-01 | -6.372E-02 | 1.0169E-01 | -1.2051E-01 | 8.2581E-02 | -2.2878E-02 |
| 2 | 68.9426 | -2.8388E-02 | 5.4797E-02 | -6.269E-02 | 5.0573E-02 | -2.041E-02 | 2.688E-04 |
| 3 | 86.8209 | -1.0467E-01 | 2.1443E-01 | -1.4238E-01 | -1.9355E-02 | 1.0904E-01 | -6.9507E-02 |
| 4 | 4.8473 | -1.154E-01 | 8.6389E-02 | 7.501E-01 | -2.4571E+00 | 3.5006E+00 | -1.8879E+00 |
| 5 | -78.2566 | -1.5772E-01 | 1.091E-01 | 3.0736E-02 | 1.3085E-02 | -1.6124E-02 | 0 |
| 6 | 46.4141 | -9.7256E-02 | 9.9548E-02 | 8.2801E-03 | 1.186E-02 | -1.7289E-02 | 0 |
| 7 | 29.7752 | -1.5951E-01 | -3.7932E-02 | 4.9498E-02 | -1.822E-02 | 6.8606E-03 | -1.2788E-03 |
| 8 | -7.3607 | -5.2E-02 | -3.9011E-02 | 3.8016E-02 | -1.6851E-02 | 3.5869E-03 | -2.8651E-04 |
| 9 | 9.5781 | 3.1443E-02 | -8.3641E-03 | 7.2344E-04 | -7.5065E-05 | 5.3379E-05 | -6.9098E-06 |
| 10 | 40.0185 | -5.5759E-02 | -9.6986E-04 | 1.0286E-02 | -3.5946E-03 | 5.2707E-04 | -2.9377E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.97 | mm | 0.106 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The r^8 term of surface 9 is printed as 7.2344E-704. It is read as 7.2344E-04: only so do the rays
  of the whole field meet.
- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.646 for 1.65 / 23.5, 1.667 for 1.67 / 20.4 the focal length is 5.987 mm and the rays meet; with
  the printed ones it is 5.874 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
