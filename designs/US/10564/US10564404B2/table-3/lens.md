# Camera lens, 9 elements, 0.72 mm, f/2.06

- lens: US10564404B2/table-3
- source: US10564404B2
- example: Table 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.72
- f_number: 2.06
- half_field_deg: 97.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly and electronic
apparatus including the same". It has 9 elements and 6 aspheric surfaces. The focal length is 0.72
mm at f/2.06, with a half field of 97.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- F-number 2.06 (focal length divided by entrance pupil diameter).
- Half field: 97.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.770 | 0.37 | 1.835 / 42.70 | element 1 |
| 2 | 2.148 | 1.27 | air |  |
| 3 | -14.453 | 0.24 | 1.740 / 49.10 | element 2, asphere |
| 4 | 1.904 | 1.25 | air | asphere |
| 5 | -2.613 | 0.18 | 1.593 / 68.60 | element 3 |
| 6 | 21.686 | 0.16 | air |  |
| 7 | 3.047 | 0.84 | 1.805 / 40.90 | element 4, asphere |
| 8 | -3.469 | 0.42 | air | asphere |
| 9 | infinity | 1.21 | 2.001 / 25.50 | element 5 |
| 10 | infinity | 1.21 | 2.001 / 25.50 | element 6 |
| 11 | infinity | 0.42 | air |  |
| 12 | infinity | 0.08 | air | stop |
| 13 | 1.505 | 0.49 | 1.729 / 54.70 | element 7 |
| 14 | -5.142 | 0.11 | 1.847 / 23.80 | element 8 |
| 15 | 1.524 | 0.07 | air |  |
| 16 | 1.951 | 0.39 | 1.689 / 52.70 | element 9, asphere |
| 17 | -3.628 | 1.02 | air | asphere |
| 18 | infinity | 0.16 | 1.517 / 64.20 | filter or cover glass |
| 19 | infinity | 0.16 | air |  |
| 20 | infinity | 0.26 | 1.517 / 64.20 | filter or cover glass |
| 21 | infinity | 0.28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 5.230175E-02 | -1.29026E-02 | 2.718709E-03 | -4.867408E-04 | 3.612638E-05 |
| 4 | 0.01855 | 2.876307E-02 | 5.488615E-02 | -6.310769E-02 | 4.486594E-02 | -1.120746E-02 |
| 7 | 0 | -2.900078E-02 | 7.151029E-03 | -5.049141E-04 | 0 | 0 |
| 8 | 0 | 6.977398E-04 | 1.542743E-03 | 4.64498E-04 | 0 | 0 |
| 16 | 0 | -3.531898E-02 | 1.572334E-02 | 2.221693E-02 | 0 | 0 |
| 17 | 0 | 3.143398E-02 | -1.590325E-03 | 6.424623E-02 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.72 | mm | 0.0105 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
