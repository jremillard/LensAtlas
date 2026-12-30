# Miniature camera lens, 6 elements, 3.22 mm, f/2.8

- lens: US8472128B2/example-8
- source: US8472128B2
- example: Example 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.22
- f_number: 2.8
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.22 mm at f/2.8, with a
half field of 34 degrees.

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
- Half field: 34 degrees.
- Image: surface 16, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -62.500000 | 0.477 | 1.544 / 55.9 | element 1, asphere |
| 2 | -1.733680 | -0.071 | air | asphere |
| 3 | infinity | 0.245 | air | stop |
| 4 | 2.409620 | 0.343 | 1.650 / 21.4 | element 2, asphere |
| 5 | 1.288430 | 0.228 | air | asphere |
| 6 | 8.665400 | 0.493 | 1.544 / 55.9 | element 3, asphere |
| 7 | -8.098400 | 0.15 | air | asphere |
| 8 | 4.620700 | 0.289 | 1.614 / 25.6 | element 4, asphere |
| 9 | 2.975010 | 0.196 | air | asphere |
| 10 | -4.121700 | 0.461 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.218300 | 0.137 | air | asphere |
| 12 | 3.313300 | 0.706 | 1.514 / 56.8 | element 6, asphere |
| 13 | 1.070160 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.341144 | air |  |
| 16 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -19.6538 | -5.98784E-02 | -9.32817E-02 | 1.58021E-01 | -3.22428E-01 | 1.85673E-01 | -2.53304E-02 |
| 2 | -8.66069 | -9.28055E-02 | -1.07523E-01 | 1.8073E-01 | -1.4098E-01 | -8.08661E-02 | 9.99106E-03 |
| 4 | -15.9045 | 7.46468E-02 | -3.08145E-01 | 4.03065E-01 | -6.76638E-01 | 8.27203E-01 | -3.88299E-01 |
| 5 | -4.27272 | -5.31186E-02 | -5.79004E-02 | -1.14861E-01 | 5.83273E-02 | 2.15383E-04 | 0 |
| 6 | -3.45802 | 8.53517E-03 | 4.57852E-04 | -1.05887E-01 | 2.95051E-02 | -1.79356E-05 | 0 |
| 7 | -20 | -8.30613E-02 | -6.89247E-02 | 8.37811E-02 | -2.70006E-01 | 3.55949E-01 | -1.46743E-01 |
| 8 | -1 | -2.1733E-01 | -1.8654E-01 | 4.02798E-01 | -3.64133E-01 | 1.59262E-01 | -2.00935E-02 |
| 9 | -1 | -2.12483E-01 | -3.30401E-02 | 1.3463E-01 | -7.45889E-02 | 3.71421E-02 | -9.35108E-03 |
| 10 | 10.1914 | 1.17011E-01 | 3.83202E-02 | -2.15807E-01 | 3.01869E-01 | -1.73534E-01 | 3.88854E-02 |
| 11 | -5.22277 | -6.79714E-02 | 1.85136E-01 | -1.23768E-01 | 6.50748E-02 | -1.76647E-02 | 6.65599E-04 |
| 12 | -1 | -1.77612E-01 | -8.19493E-03 | 3.96939E-02 | -9.48961E-03 | -2.21593E-03 | 1.00118E-03 |
| 13 | -4.93679 | -1.12027E-01 | 3.76893E-02 | -1.24325E-02 | 2.84574E-03 | -4.2638E-04 | 2.33846E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.22 | mm | 0.0129 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.191 for the last distance. There the rays do not meet: they come together
  0.3429 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
