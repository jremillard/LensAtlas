# Miniature camera lens, 5 elements, 4.18 mm, f/2.85

- lens: US8369029B2/example-1
- source: US8369029B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.18
- f_number: 2.85
- half_field_deg: 33.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 4.18 mm at f/2.85, with a
half field of 33.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.85 (focal length divided by entrance pupil diameter).
- Half field: 33.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop |
| 2 | 2.036760 | 0.88 | 1.544 / 55.9 | element 1, asphere |
| 3 | -6.230740 | 0.282 | air | asphere |
| 4 | -7.757784 | 0.424 | 1.634 / 23.8 | element 2, asphere |
| 5 | 4.827075 | 0.16 | air | asphere |
| 6 | infinity | 0.128 | air |  |
| 7 | -100.000000 | 0.317 | 1.634 / 23.8 | element 3, asphere |
| 8 | -20.302263 | 0.197 | air | asphere |
| 9 | -2.646432 | 0.637 | 1.544 / 55.9 | element 4, asphere |
| 10 | -0.944067 | 0.374 | air | asphere |
| 11 | -4.355796 | 0.34 | 1.530 / 55.8 | element 5, asphere |
| 12 | 1.494423 | 0.8 | air | asphere |
| 13 | infinity | 0.2 | 1.516 / 64.1 | filter or cover glass |
| 14 | infinity | 0.443 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -14.2208 | 1.73171E-01 | -2.19962E-01 | 2.31412E-01 | -2.31084E-01 | 1.90139E-01 | -1.0242E-01 |
| 3 | -44.5934 | -4.17399E-02 | 6.15343E-02 | -2.95688E-01 | 4.01471E-01 | -1.22296E-01 | -1.2386E-01 |
| 4 | -91 | 3.7504E-02 | -9.53714E-02 | 2.67697E-01 | -8.6604E-01 | 1.38914E+00 | -8.14948E-01 |
| 5 | 14.7374 | 5.58356E-02 | -7.10038E-02 | 1.06098E-01 | -3.15992E-01 | 3.92369E-01 | -1.66284E-01 |
| 7 | -91 | -8.9223E-02 | -1.15769E-01 | 3.7466E-01 | -4.67083E-01 | 2.22744E-01 | 0 |
| 8 | -91 | -8.03935E-02 | -9.63703E-02 | 1.41869E-01 | -5.78265E-02 | 2.00041E-02 | 0 |
| 9 | 1.74954 | 4.79701E-02 | 5.49222E-02 | -2.11643E-01 | 3.0931E-01 | -1.70177E-01 | 3.34514E-02 |
| 10 | -4.41243 | -6.85281E-02 | 1.29451E-01 | -1.14726E-01 | 6.66127E-02 | -1.78138E-02 | 1.3079E-03 |
| 11 | -62.8834 | -2.15242E-02 | -2.74337E-02 | 1.24934E-02 | -7.70927E-04 | -2.15167E-04 | 1.96793E-05 |
| 12 | -11.271 | -6.10341E-02 | 1.57564E-02 | -5.48171E-03 | 1.42234E-03 | -2.24585E-04 | 1.54051E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.18 | mm | 0.0167 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
