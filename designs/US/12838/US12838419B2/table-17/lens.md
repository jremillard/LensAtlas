# Miniature camera lens, 3 elements, 4 mm, f/1.94

- lens: US12838419B2/table-17
- source: US12838419B2
- example: Table 17, TABLE-US-00017 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4
- f_number: 1.94
- half_field_deg: 27.54
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAG Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 3 elements and 4 aspheric surfaces. The focal length is 4 mm at f/1.94, with a half field of
27.54 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 2.091 behind surface 1, as printed in the patent.
- F-number 1.94 (focal length divided by entrance pupil diameter).
- Half field: 27.54 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.442 | 1.776 | 1.7130 / 53.87 | element 1 |
| 2 | 5.319 | 0.82 | air |  |
| 3 | -4.639 | 1.303 | 1.6613 / 20.37 | element 2, asphere |
| 4 | -1.508 | 0.14 | air | asphere |
| 5 | 2.138 | 0.348 | 1.6613 / 20.37 | element 3, asphere |
| 6 | 1.072 | 0.752 | air | asphere |
| 7 | infinity | 0.3 | 1.5168 / 64.17 | filter or cover glass |
| 8 | infinity | 0.05 | air |  |
| 9 | infinity | 0.4 | 1.5168 / 64.17 | filter or cover glass |
| 10 | infinity | 0.045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 13.9 | -1.0045E-01 | 8.0964E-01 | -1.2699E+01 | 1.1483E+02 | -6.7922E+02 | 2.7717E+03 | -8.0466E+03 | 1.689E+04 | -2.5713E+04 | 2.8108E+04 | -2.1481E+04 | 1.0883E+04 | -3.28E+03 | 4.44E+02 |
| 4 | -3.6545 | -6.8164E-01 | 2.8433E+00 | -8.6631E+00 | 1.787E+01 | -2.2736E+01 | 1.0333E+01 | 2.0897E+01 | -5.0794E+01 | 5.6729E+01 | -3.9476E+01 | 1.7933E+01 | -5.1882E+00 | 8.7E-01 | -6.44E-02 |
| 5 | -31.193 | -1.0901E+00 | 3.1909E+00 | -7.0179E+00 | 1.144E+01 | -1.3683E+01 | 1.2049E+01 | -7.8215E+00 | 3.7271E+00 | -1.2867E+00 | 3.1343E-01 | -5.1287E-02 | 5.1285E-03 | -2.52E-04 | 2.54E-06 |
| 6 | -10.1851 | -3.4749E-01 | 6.834E-01 | -1.0587E+00 | 1.2679E+00 | -1.1838E+00 | 8.7583E-01 | -5.1442E-01 | 2.3615E-01 | -8.2458E-02 | 2.1167E-02 | -3.8268E-03 | 4.5752E-04 | -3.23E-05 | 1.01E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4 | mm | 0.016 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
