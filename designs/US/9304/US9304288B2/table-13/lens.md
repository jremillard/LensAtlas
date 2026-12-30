# Miniature camera lens, 5 elements, 3.98 mm, f/1.9

- lens: US9304288B2/table-13
- source: US9304288B2
- example: TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.98
- f_number: 1.9
- half_field_deg: 36.34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographing lens and
photographing apparatus". It has 5 elements and 10 aspheric surfaces. The focal length is 3.98 mm at
f/1.9, with a half field of 36.34 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- F-number 1.9 (focal length divided by entrance pupil diameter).
- Half field: 36.34 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | -2500.000 | 0.736 | 1.544 / 56.09 | element 1, asphere |
| 3 | -2.513 | 0.04 | air | asphere |
| 4 | 2.810 | 0.4 | 1.651 / 21.53 | element 2, asphere |
| 5 | 1.544 | 0.187 | air | asphere |
| 6 | 2.446 | 0.801 | 1.544 / 56.09 | element 3, asphere |
| 7 | 5.089 | 0.645 | air | asphere |
| 8 | -4.282 | 0.757 | 1.544 / 56.09 | element 4, asphere |
| 9 | -0.966 | 0.059 | air | asphere |
| 10 | 4.007 | 0.5 | 1.544 / 56.09 | element 5, asphere |
| 11 | 0.822 | 0.426 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.20 | filter or cover glass |
| 13 | infinity | 0.84 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -5.939E-02 | -3.2894E-03 | -5.7245E-03 | 2.9888E-04 | 0 | 0 |
| 3 | 0 | -1.5994E-02 | -7.5062E-03 | 0 | 0 | 0 | 0 |
| 4 | 0 | -3.0586E-02 | -2.7023E-03 | 3.9594E-03 | -2.2081E-03 | 0 | 0 |
| 5 | 0 | -8.0308E-02 | -1.5157E-02 | 7.1354E-03 | -7.4399E-03 | 0 | 0 |
| 6 | 0 | 1.9525E-03 | -1.4559E-02 | 1.1328E-02 | -4.5401E-03 | 0 | 0 |
| 7 | 0 | -1.2034E-02 | -1.2424E-02 | 0 | 0 | 0 | 0 |
| 8 | 0 | 4.2205E-02 | 6.9982E-03 | -4.4999E-02 | 2.8235E-02 | -9.073E-03 | 0 |
| 9 | -5.5298 | -3.5237E-02 | 5.777E-02 | -2.613E-02 | 6.2679E-03 | -6.6199E-04 | 0 |
| 10 | 0 | -9.3297E-02 | 2.8431E-02 | -3.5119E-03 | 1.2193E-04 | -4.0383E-07 | 0 |
| 11 | -5.378 | -6.5603E-02 | 2.7662E-02 | -8.5024E-03 | 1.6226E-03 | -1.6506E-04 | 6.5402E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.98 | mm | 0.0159 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
