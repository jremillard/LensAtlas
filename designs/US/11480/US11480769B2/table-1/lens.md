# Miniature camera lens, 8 elements, 3.152 mm, f/1.9

- lens: US11480769B2/table-1
- source: US11480769B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.152
- f_number: 1.9
- half_field_deg: 42.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 8 elements and 16 aspheric surfaces. The focal length is 3.152 mm at f/1.9, with a half field of
42.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2 behind surface 1, as printed in the patent.
- F-number 1.9 (focal length divided by entrance pupil diameter).
- Half field: 42.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.717 | 0.384 | 1.5439 / 55.95 | element 1, asphere |
| 2 | 3.254 | 0.024 | air | asphere |
| 3 | 1.950 | 0.348 | 1.6400 / 23.54 | element 2, asphere |
| 4 | 1.784 | 0.208 | air | asphere |
| 5 | 6.431 | 0.289 | 1.5439 / 55.95 | element 3, asphere |
| 6 | -11.419 | 0.051 | air | asphere |
| 7 | -21.369 | 0.158 | 1.5661 / 37.71 | element 4, asphere |
| 8 | -15.395 | 0.068 | air | asphere |
| 9 | -36.456 | 0.175 | 1.5439 / 55.95 | element 5, asphere |
| 10 | -9.922 | 0.11 | air | asphere |
| 11 | -2.116 | 0.156 | 1.6400 / 23.54 | element 6, asphere |
| 12 | -3.025 | 0.24 | air | asphere |
| 13 | 2.908 | 0.764 | 1.5439 / 55.95 | element 7, asphere |
| 14 | -5.578 | 0.345 | air | asphere |
| 15 | 46.705 | 0.264 | 1.5346 / 55.69 | element 8, asphere |
| 16 | 1.326 | 0.212 | air | asphere |
| 17 | infinity | 0.21 | 1.5170 / 64.20 | filter or cover glass |
| 18 | infinity | 0.206 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.076732 | 5.0124E-03 | 1.2612E-02 | 2.9449E-02 | -4.163E-02 | 7.261E-02 | -5.8502E-02 | 6.508E-02 |
| 2 | -133.23 | -1.7673E-01 | 4.5108E-01 | -3.709E-01 | 3.6202E-01 | -4.3758E-01 | -2.5334E-01 | 6.7087E-01 |
| 3 | -32.307 | -1.3823E-01 | 3.679E-01 | -4.813E-01 | 4.6492E-01 | -2.6979E-01 | -4.6523E-01 | 5.714E-01 |
| 4 | -11.634 | 1.3411E-01 | -2.3517E-01 | 4.7884E-01 | -5.844E-01 | 3.1738E-01 | -2.6658E-02 | -4.024E-02 |
| 5 | -12.228 | -3.4063E-03 | -3.7275E-03 | 1.1664E-02 | -3.7523E-02 | 5.5405E-02 | 7.6007E-02 | -6.3203E-02 |
| 6 | 112.96 | -4.8457E-03 | -3.3308E-02 | 1.4273E-03 | -1.5155E-03 | -1.0607E-02 | -6.7469E-03 | 6.0096E-02 |
| 7 | 434.23 | -3.2026E-02 | 1.0666E-02 | -9.6027E-03 | -6.3972E-03 | 3.3356E-03 | 8.1947E-03 | -5.817E-03 |
| 8 | 55.271 | -2.0813E-02 | -3.6372E-02 | -1.4288E-03 | -4.185E-03 | -1.1159E-03 | -2.8532E-03 | 6.7118E-05 |
| 9 | 1144.7 | -5.9513E-02 | -3.1455E-02 | -2.3466E-02 | 4.4388E-03 | 1.0877E-03 | 4.7242E-04 | -8.4964E-04 |
| 10 | 67.901 | -1.7538E-01 | 1.1455E-01 | -1.0701E-01 | -1.1694E-01 | 3.0803E-01 | -2.0752E-01 | 4.5363E-02 |
| 11 | 1.186 | -4.5472E-02 | 2.3191E-01 | -4.2921E-01 | 3.9873E-01 | -1.7441E-01 | 2.2992E-02 | -1.0882E-03 |
| 12 | -17.143 | -1.4871E-01 | 2.6588E-01 | -3.028E-01 | 2.1805E-01 | -8.0312E-02 | 1.1906E-02 | 1.7897E-04 |
| 13 | -17.044 | -4.2712E-02 | 5.2091E-02 | -8.717E-02 | 5.2159E-02 | -1.7321E-02 | 2.6097E-03 | -5.4587E-05 |
| 14 | -86.067 | 3.034E-03 | 1.0022E-02 | -2.6892E-02 | 1.1151E-02 | -1.7264E-03 | 8.0044E-05 | -3.9441E-06 |
| 15 | 339.94 | -3.4403E-01 | 1.8795E-01 | -5.8711E-02 | 1.3497E-02 | -2.278E-03 | 2.3159E-04 | -1.0021E-05 |
| 16 | -3.4462 | -2.3369E-01 | 1.6113E-01 | -7.5278E-02 | 2.2776E-02 | -4.1773E-03 | 4.1478E-04 | -1.7017E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.152 | mm | 0.0156 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The printed angle is the full field; half of it is given here.
