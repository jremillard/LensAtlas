# Miniature camera lens, 6 elements, 3.87 mm, f/2.8

- lens: US8477431B2/example-1
- source: US8477431B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.87
- f_number: 2.8
- half_field_deg: 35.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.87 mm at f/2.8, with a
half field of 35.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2.8 (focal length divided by entrance pupil diameter).
- Half field: 35.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.299380 | 0.39 | 1.535 / 56.3 | element 1, asphere |
| 2 | 6.042600 | 0.065 | air | asphere |
| 3 | infinity | 0.052 | air | stop |
| 4 | 3.957100 | 0.397 | 1.530 / 55.8 | element 2, asphere |
| 5 | -623.630000 | 0.201 | air | asphere |
| 6 | -4.270400 | 0.322 | 1.634 / 23.8 | element 3, asphere |
| 7 | 7.961400 | 0.18 | air | asphere |
| 8 | 17.774100 | 0.708 | 1.544 / 55.9 | element 4, asphere |
| 9 | -2.176520 | 0.411 | air | asphere |
| 10 | -1.591770 | 0.46 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.921370 | 0.215 | air | asphere |
| 12 | -10.195200 | 0.679 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.148330 | 0.7 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -18.277 | 1.91789E-01 | -1.89726E-01 | 1.88618E-01 | -9.73631E-02 | 4.72165E-02 | -2.85768E-02 |
| 2 | -1 | -1.6302E-02 | 3.80545E-02 | -1.29E-01 | 3.96421E-01 | -5.62962E-01 | 3.20589E-01 |
| 4 | -12.1404 | -5.01679E-02 | -8.15397E-02 | 2.88822E-01 | -1.03025E+00 | 1.41232E+00 | -6.99005E-01 |
| 5 | -1 | -1.51877E-01 | -1.28738E-01 | 8.80583E-02 | -4.02823E-01 | 4.54029E-01 | -1.16216E-01 |
| 6 | -1 | -2.06738E-01 | -1.38152E-01 | 2.60074E-01 | -5.05031E-01 | 3.50501E-01 | 0 |
| 7 | 50 | -1.26479E-01 | -3.70087E-02 | 1.03657E-01 | -8.89162E-02 | 1.39116E-02 | 0 |
| 8 | -50 | -7.00177E-02 | 4.93941E-02 | -2.0558E-01 | 2.74126E-01 | -1.94034E-01 | 4.73734E-02 |
| 9 | 0.564394 | -4.89152E-02 | 1.18427E-02 | -5.76545E-03 | -7.1606E-03 | 0 | 0 |
| 10 | 0.202874 | 4.87853E-02 | 8.2637E-03 | 2.67704E-03 | 3.26837E-03 | 0 | 0 |
| 11 | -3.51178 | -1.17333E-01 | 1.53898E-01 | -1.35653E-01 | 6.94703E-02 | -1.46465E-02 | 7.42093E-04 |
| 12 | -1 | -6.4368E-02 | -1.85155E-02 | 7.33201E-03 | -1.79664E-03 | -8.6873E-05 | 1.16993E-04 |
| 13 | -6.87251 | -6.52552E-02 | 2.29997E-02 | -7.8296E-03 | 1.58772E-03 | -1.92529E-04 | 1.05196E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.87 | mm | 0.0155 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
