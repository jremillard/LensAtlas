# Miniature camera lens, 6 elements, 4.44 mm, f/2.8

- lens: US8379323B2/table-12
- source: US8379323B2
- example: Example 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.44
- f_number: 2.8
- half_field_deg: 32.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 4.44 mm at f/2.8, with a
half field of 32.5 degrees.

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
- Half field: 32.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.640170 | 0.646 | 1.543 / 56.5 | element 1, asphere |
| 2 | 17.241400 | 0.093 | air | asphere |
| 3 | infinity | 0.007 | air | stop |
| 4 | 3.720100 | 0.264 | 1.607 / 26.6 | element 2, asphere |
| 5 | 1.742210 | 0.45 | air | asphere |
| 6 | -9.793700 | 0.27 | 1.650 / 21.4 | element 3, asphere |
| 7 | 8.687800 | 0.15 | air | asphere |
| 8 | -23.901200 | 0.971 | 1.535 / 56.3 | element 4, asphere |
| 9 | -0.941070 | 0.388 | air | asphere |
| 10 | -0.860020 | 0.32 | 1.543 / 56.5 | element 5, asphere |
| 11 | -1.246480 | 0.45 | air | asphere |
| 12 | -1.078740 | 0.741 | 1.543 / 56.5 | element 6, asphere |
| 13 | -1.948980 | 0.4 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.283 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.230954 | 3.2335E-02 | 3.50068E-02 | -2.81403E-02 | 8.90638E-02 | -6.91502E-02 | 3.26572E-02 | 0 |
| 2 | -1 | 6.95712E-02 | 1.67078E-02 | 5.89364E-02 | -1.95807E-01 | 1.31186E-01 | -4.96493E-02 | 0 |
| 4 | -6.70753 | -7.10336E-02 | 1.06475E-01 | -2.61687E-01 | 4.5998E-02 | -1.25981E-01 | 8.4437E-02 | 0 |
| 5 | -1 | -1.19385E-01 | 1.15354E-01 | -1.97764E-01 | -1.45757E-02 | 1.52088E-02 | -2.31998E-03 | 0 |
| 6 | -10.0036 | -3.10279E-01 | 1.11952E-01 | -1.22369E-01 | 9.10576E-02 | -1.53279E-02 | -9.49352E-03 | 0 |
| 7 | -1 | -3.01676E-01 | 1.86846E-01 | -1.27716E-01 | 7.94166E-02 | -4.12198E-04 | -4.15937E-03 | 0 |
| 8 | -1 | -1.12349E-01 | 8.289E-02 | 8.60958E-03 | -1.95831E-02 | 6.25457E-03 | -8.81206E-04 | 0 |
| 9 | -1.59812 | -3.2363E-03 | 3.23587E-03 | 5.68423E-03 | 1.70748E-03 | 1.44754E-04 | 0 | 0 |
| 10 | -2.1854 | 1.91544E-02 | 5.75434E-03 | 9.08754E-04 | 1.58522E-05 | -5.50743E-05 | 0 | 0 |
| 11 | -0.720033 | 8.83555E-02 | -3.46715E-02 | 3.53721E-02 | -1.09864E-02 | 1.19917E-03 | -1.82235E-05 | 0 |
| 12 | -1.20377 | 1.26813E-01 | -3.89842E-02 | 7.54402E-03 | -7.0666E-04 | 4.4128E-05 | -5.20619E-06 | -6.4001E-08 |
| 13 | -1 | 9.4989E-02 | -2.80884E-02 | 2.64569E-03 | 7.16676E-05 | -1.88415E-05 | -2.78399E-06 | 3.67008E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.44 | mm | 0.0178 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Terms that a line break had cut in the text of the patent were added.
