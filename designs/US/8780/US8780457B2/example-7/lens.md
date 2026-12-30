# Miniature camera lens, 6 elements, 3.74 mm, f/2.25

- lens: US8780457B2/example-7
- source: US8780457B2
- example: Example 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.74
- f_number: 2.25
- half_field_deg: 18.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical photographing
system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.74 mm at f/2.25, with a
half field of 18.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.25 (focal length divided by entrance pupil diameter).
- Half field: 18.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.243 | air | stop |
| 2 | 1.529 | 0.448 | 1.544 / 55.9 | element 1, asphere |
| 3 | 9.050 | 0.262 | air | asphere |
| 4 | -3.292 | 0.224 | 1.640 / 23.3 | element 2, asphere |
| 5 | 691.706 | 0.157 | air | asphere |
| 6 | 4.184 | 0.493 | 1.544 / 55.9 | element 3, asphere |
| 7 | -5.358 | 0.163 | air | asphere |
| 8 | -2.125 | 0.25 | 1.608 / 25.7 | element 4, asphere |
| 9 | -3.529 | 0.23 | air | asphere |
| 10 | -2.078 | 0.625 | 1.530 / 55.8 | element 5, asphere |
| 11 | -0.939 | 0.253 | air | asphere |
| 12 | 13.223 | 0.533 | 1.535 / 56.3 | element 6, asphere |
| 13 | 1.095 | 0.45 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.494 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.071823 | 1.1397E-02 | 4.175E-02 | 6.5444E-02 | -4.8179E-01 | 9.3693E-01 | -6.4782E-01 | 0 |
| 3 | 37.073 | 1.3738E-02 | 3.1004E-02 | -2.7508E-01 | 6.4252E-01 | -8.8682E-01 | 2.6438E-01 | 0 |
| 4 | -6.5921 | 2.7355E-02 | 2.0302E-01 | -1.0189E+00 | 2.1313E+00 | -2.6896E+00 | 1.2853E+00 | 0 |
| 5 | -1 | -7.2897E-02 | 4.3274E-01 | -1.1179E+00 | 1.8104E+00 | -1.7295E+00 | 7.3644E-01 | 0 |
| 6 | -5.3867 | -2.5957E-01 | 2.6036E-01 | -5.1863E-01 | 6.371E-01 | -4.7898E-01 | 1.5877E-01 | 0 |
| 7 | 0.21461 | -1.2894E-01 | -2.0494E-02 | 7.6829E-03 | -7.5043E-03 | 3.3789E-03 | 0 | 0 |
| 8 | 0.2313 | -2.4392E-02 | 1.1377E-02 | -3.0817E-02 | 0 | 0 | 0 | 0 |
| 9 | 0.99981 | -1.0207E-02 | -1.9047E-02 | 5.3343E-03 | 4.1228E-03 | -1.0054E-03 | 0 | 0 |
| 10 | -0.019585 | -2.7991E-02 | -1.4014E-01 | -1.0299E-02 | 2.6286E-01 | -1.7728E-01 | 3.469E-02 | 0 |
| 11 | -1.0165 | 1.2262E-01 | -2.0621E-01 | 1.0817E-01 | 1.8965E-02 | -1.9239E-02 | 2.7011E-03 | 0 |
| 12 | -1.1536 | -1.2807E-01 | -1.0145E-01 | 2.0719E-01 | -1.416E-01 | 4.7817E-02 | -7.9005E-03 | 5.0955E-04 |
| 13 | -4.3306 | -1.369E-01 | 6.6894E-02 | -2.1552E-02 | 4.0844E-03 | -4.5972E-04 | 2.9078E-05 | -7.522E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.74 | mm | 0.015 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
