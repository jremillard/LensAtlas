# Miniature camera lens, 5 elements, 2.81 mm, f/2.4

- lens: US9291801B2/table-5
- source: US9291801B2
- example: TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.81
- f_number: 2.4
- half_field_deg: 12
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 2.81 mm at f/2.4, with a half field of 12 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 2.4 (focal length divided by entrance pupil diameter).
- Half field: 12 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.246 | 0.6 | 1.531 / 56.0 | element 1, asphere |
| 2 | 19.624 | 0.694 | air | asphere |
| 3 | 92.599 | 0.6 | 1.531 / 56.0 | element 2, asphere |
| 4 | 1.957 | 2.227 | air | asphere |
| 5 | -7.330 | 1.212 | 1.531 / 56.0 | element 3, asphere |
| 6 | -2.483 | 1.117 | air | asphere |
| 7 | infinity | 0.328 | air | stop |
| 8 | 2.502 | 1.561 | 1.531 / 56.0 | element 4, asphere |
| 9 | -1.902 | 0.1 | air | asphere |
| 10 | -1.585 | 0.37 | 1.634 / 23.9 | element 5, asphere |
| 11 | -5.886 | 0.7 | air | asphere |
| 12 | infinity | 0.7 | 1.517 / 64.1 | filter or cover glass |
| 13 | infinity | 1.529 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | -6.122E-03 | 1.325E-04 |
| 2 | 0 | 1.089E-02 | 1.092E-03 |
| 3 | 0 | 3.432E-02 | -3.574E-03 |
| 4 | 0 | 1.645E-02 | -8.742E-03 |
| 5 | 0 | -6.754E-03 | 5.487E-04 |
| 6 | 0 | 6.659E-03 | -1.22E-04 |
| 8 | 0 | 1.369E-02 | -3.183E-03 |
| 9 | 0 | 3.005E-02 | -3.68E-03 |
| 10 | 0 | 6.832E-02 | 2.619E-03 |
| 11 | 0 | 4.299E-02 | 8.764E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.81 | mm | 0.0112 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
