# Miniature camera lens, 6 elements, 4.24 mm, f/1.93

- lens: US8854745B1/example-5
- source: US8854745B1
- example: Example 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.24
- f_number: 1.93
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.24 mm at f/1.93, with a half field of
37.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 1.93 (focal length divided by entrance pupil diameter).
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.419 | air | stop |
| 2 | 1.601 | 0.661 | 1.544 / 55.9 | element 1, asphere |
| 3 | infinity | 0.049 | air | asphere |
| 4 | 10.305 | 0.251 | 1.633 / 23.4 | element 2, asphere |
| 5 | 2.399 | 0.444 | air | asphere |
| 6 | 7.935 | 0.412 | 1.544 / 55.9 | element 3, asphere |
| 7 | 7.531 | 0.209 | air | asphere |
| 8 | -52.184 | 0.48 | 1.544 / 55.9 | element 4, asphere |
| 9 | -3.755 | 0.154 | air | asphere |
| 10 | -1.497 | 0.31 | 1.607 / 26.6 | element 5, asphere |
| 11 | -1.765 | 0.102 | air | asphere |
| 12 | 2.331 | 0.942 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.452 | -0.45 | air | asphere |
| 14 | infinity | 1 | air |  |
| 15 | infinity | 0.2 | 1.517 / 64.2 | filter or cover glass |
| 16 | infinity | 0.429 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.20448 | -5.3811E-03 | 2.5985E-03 | 1.4283E-02 | -7.1374E-02 | 8.586E-02 | -3.7118E-02 | 0 |
| 3 | -1 | -3.9282E-03 | 4.4613E-02 | -7.085E-02 | 8.4187E-02 | -7.5173E-02 | 2.095E-02 | 0 |
| 4 | -19.988 | -4.5133E-02 | 1.6772E-01 | -2.5736E-01 | 3.1392E-01 | -2.4184E-01 | 7.7222E-02 | 0 |
| 5 | -3.0532 | -6.8752E-03 | 1.5114E-01 | -1.534E-01 | 1.3794E-01 | -6.8831E-02 | 3.3758E-02 | 0 |
| 6 | -5.1754 | -9.9436E-02 | 4.8321E-02 | -1.6856E-01 | 2.2959E-01 | -1.8405E-01 | 5.9754E-02 | 0 |
| 7 | -19.997 | -8.9436E-02 | 4.5007E-02 | -1.4186E-01 | 1.5361E-01 | -9.7905E-02 | 2.4715E-02 | 0 |
| 8 | 3 | -7.8556E-02 | -3.0684E-02 | 1.0303E-01 | -1.6582E-01 | 1.5759E-01 | -7.9372E-02 | 1.5336E-02 |
| 9 | -7.0095 | -4.6066E-02 | -1.7825E-01 | 1.5476E-01 | 4.4261E-02 | -9.0881E-02 | 3.5397E-02 | -4.5167E-03 |
| 10 | -3.0881 | 3.6936E-01 | -7.8809E-01 | 8.6439E-01 | -5.2278E-01 | 1.7641E-01 | -3.1035E-02 | 2.2105E-03 |
| 11 | -2.1962 | 1.7952E-01 | -2.2234E-01 | 1.6494E-01 | -7.0463E-02 | 1.7593E-02 | -2.3872E-03 | 1.3513E-04 |
| 12 | -19.957 | -1.2967E-01 | 1.592E-02 | 7.5505E-03 | -1.6489E-03 | -8.9249E-05 | 4.6481E-05 | -3.1562E-06 |
| 13 | -6.0159 | -5.8438E-02 | 1.4974E-02 | -2.7991E-03 | 1.4802E-04 | 3.7095E-05 | -7.7588E-06 | 4.5383E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.24 | mm | 0.017 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
