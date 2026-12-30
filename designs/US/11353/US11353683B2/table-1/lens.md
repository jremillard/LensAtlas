# Miniature camera lens, 4 elements, 2.566 mm, f/2.05

- lens: US11353683B2/table-1
- source: US11353683B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.566
- f_number: 2.05
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 4 elements and 8 aspheric surfaces. The focal length is 2.566 mm at f/2.05, with a half field of
20 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.009 behind surface 1, as printed in the patent.
- F-number 2.05 (focal length divided by entrance pupil diameter).
- Half field: 20 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.799 | 0.708 | 1.5444 / 55.82 | element 1, asphere |
| 2 | -13.967 | 0.088 | air | asphere |
| 3 | 5.016 | 0.93 | 1.6610 / 20.53 | element 2, asphere |
| 4 | 2.521 | 0.298 | air | asphere |
| 5 | -10.285 | 0.628 | 1.5444 / 55.82 | element 3, asphere |
| 6 | -0.683 | 0.03 | air | asphere |
| 7 | 1.281 | 0.261 | 1.5444 / 55.82 | element 4, asphere |
| 8 | 0.511 | 0.6 | air | asphere |
| 9 | infinity | 0.21 | 1.5168 / 64.17 | filter or cover glass |
| 10 | infinity | 0.413 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -8.1163 | -1.9393E-01 | 5.0525E+00 | -7.6275E+01 | 6.6093E+02 | -3.5315E+03 | 1.1789E+04 | -2.3951E+04 | 2.7083E+04 | -1.3066E+04 |
| 2 | 162.49 | -5.6039E-01 | 8.0877E-01 | -2.0223E+00 | 5.8558E+00 | -1.4857E+01 | 3.5393E+01 | -6.5178E+01 | 7.0463E+01 | -3.1904E+01 |
| 3 | -4.6312 | -5.2424E-01 | 1.4912E+00 | -9.3536E+00 | 4.4637E+01 | -1.3449E+02 | 2.5839E+02 | -3.068E+02 | 2.0522E+02 | -5.9234E+01 |
| 4 | 1.3343 | -2.1948E-01 | 9.5325E-01 | -3.3253E+00 | 7.6247E+00 | -1.1699E+01 | 1.1969E+01 | -7.8424E+00 | 2.9754E+00 | -4.9685E-01 |
| 5 | 69.728 | -4.8933E-01 | 2.5127E+00 | -8.1354E+00 | 1.8279E+01 | -2.825E+01 | 2.9096E+01 | -1.8896E+01 | 6.982E+00 | -1.1191E+00 |
| 6 | -1.3769 | 7.0154E-01 | -2.8719E+00 | 8.8812E+00 | -1.9832E+01 | 2.9906E+01 | -2.9284E+01 | 1.7683E+01 | -5.9141E+00 | 8.3048E-01 |
| 7 | -5.3466 | -4.3526E-02 | -2.0744E-01 | 2.2527E-01 | -1.133E-01 | 3.2107E-02 | -4.6926E-03 | 1.5878E-04 | 4.0334E-05 | -3.7204E-06 |
| 8 | -2.9767 | -1.0189E-01 | -5.0699E-02 | 1.1566E-01 | -9.4764E-02 | 4.607E-02 | -1.4159E-02 | 2.6722E-03 | -2.8006E-04 | 1.2386E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.566 | mm | 0.012 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 20 deg | 1 | mm | 0.02 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The printed angle is the full field; half of it is given here.
