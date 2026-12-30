# Miniature camera lens, 5 elements, 4.25 mm, f/2.8

- lens: US8369029B2/example-6
- source: US8369029B2
- example: Example 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.25
- f_number: 2.8
- half_field_deg: 33.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 4.25 mm at f/2.8, with a
half field of 33.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.8 (focal length divided by entrance pupil diameter).
- Half field: 33.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.179 | air | stop |
| 2 | 1.699185 | 0.564 | 1.544 / 55.9 | element 1, asphere |
| 3 | -29.874824 | 0.231 | air | asphere |
| 4 | -27.107617 | 0.276 | 1.650 / 21.4 | element 2, asphere |
| 5 | 3.880729 | 0.531 | air | asphere |
| 6 | -16.628363 | 0.389 | 1.544 / 55.9 | element 3, asphere |
| 7 | -23.752969 | 0.221 | air | asphere |
| 8 | -2.867529 | 0.701 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.168820 | 0.571 | air | asphere |
| 10 | -8.348821 | 0.544 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.984392 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.516 / 64.1 | filter or cover glass |
| 13 | infinity | 0.309 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -8.74752 | 2.05487E-01 | -1.94297E-01 | 2.57694E-01 | -2.59323E-01 | 2.04928E-01 | -9.87673E-02 |
| 3 | -2 | 2.11486E-02 | 6.14295E-02 | -2.566E-01 | 3.47431E-01 | 4.3132E-02 | -2.54629E-01 |
| 4 | -1 | 3.72781E-02 | -7.22502E-02 | 3.1531E-01 | -8.77767E-01 | 1.3156E+00 | -7.52179E-01 |
| 5 | 8.14711 | 1.91648E-03 | -2.09256E-02 | 1.23755E-01 | -3.04789E-01 | 4.39831E-01 | -2.24312E-01 |
| 6 | -1 | -1.50398E-01 | -1.75748E-01 | 3.74743E-01 | -4.35413E-01 | 2.13614E-01 | 0 |
| 7 | -1 | -1.0618E-01 | -1.41836E-01 | 1.36109E-01 | -5.52458E-02 | 1.32038E-02 | 0 |
| 8 | 2.54783 | 3.38942E-02 | 3.24926E-02 | -2.14631E-01 | 3.11662E-01 | -1.68432E-01 | 3.33122E-02 |
| 9 | -4.72428 | -1.16133E-01 | 1.31549E-01 | -1.13866E-01 | 6.73514E-02 | -1.75138E-02 | 1.44563E-03 |
| 10 | 1.99173 | -1.23605E-02 | -2.94702E-02 | 1.22142E-02 | -7.80001E-04 | -2.06224E-04 | 2.44628E-05 |
| 11 | -8.45858 | -5.58785E-02 | 1.44546E-02 | -5.84318E-03 | 1.54507E-03 | -2.07424E-04 | 1.11486E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.25 | mm | 0.017 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
