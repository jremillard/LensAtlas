# Miniature camera lens, 6 elements, 3.95 mm, f/2.4

- lens: US9013807B1/example-7
- source: US9013807B1
- example: Example 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.95
- f_number: 2.4
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly,
imaging device and mobile terminal". It has 6 elements and 12 aspheric surfaces. The focal length is
3.95 mm at f/2.4, with a half field of 38.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2.4 (focal length divided by entrance pupil diameter).
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.949 | 0.563 | 1.544 / 55.9 | element 1, asphere |
| 2 | -2.581 | -0.107 | air | asphere |
| 3 | infinity | 0.177 | air | stop |
| 4 | -20.515 | 0.265 | 1.634 / 23.8 | element 2, asphere |
| 5 | 3.190 | 0.578 | air | asphere |
| 6 | 7.250 | 0.448 | 1.544 / 55.9 | element 3, asphere |
| 7 | 29.110 | 0.599 | air | asphere |
| 8 | -4.452 | 0.784 | 1.535 / 56.3 | element 4, asphere |
| 9 | -1.034 | 0.12 | air | asphere |
| 10 | -7.756 | 0.28 | 1.640 / 23.3 | element 5, asphere |
| 11 | 9.677 | 0.104 | air | asphere |
| 12 | 2.700 | 0.478 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.011 | 0.75 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.315 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -6.3877 | -2.7591E-02 | -2.1332E-02 | -7.1007E-03 | -1.2589E-02 | 1.9307E-02 | -1.0583E-02 |
| 2 | -19.72 | -2.1825E-02 | -3.6086E-02 | 1.8236E-02 | -1.8073E-02 | 3.6629E-03 | 2.8955E-03 |
| 4 | 3 | 6.4036E-02 | -1.9739E-02 | 1.9567E-02 | -1.8592E-02 | 1.463E-02 | -4.9496E-03 |
| 5 | -33.621 | 2.2044E-02 | 6.949E-03 | 1.1037E-02 | -2.2037E-02 | 2.2933E-02 | -7.5622E-03 |
| 6 | 3 | -1.1348E-01 | -2.5715E-03 | 1.0616E-02 | -1.5673E-02 | 8.1293E-03 | 0 |
| 7 | -9.2587 | -8.5952E-02 | -2.2623E-02 | 1.0494E-02 | -4.6839E-03 | 5.1014E-04 | 0 |
| 8 | 1.858 | -5.6673E-03 | -6.309E-03 | -2.3922E-02 | 1.5919E-02 | -3.5892E-03 | 3.438E-04 |
| 9 | -2.8867 | -2.0595E-02 | -9.8838E-03 | 2.0454E-05 | 2.9552E-04 | 3.6448E-04 | 0 |
| 10 | -20 | 6.3958E-03 | -7.9142E-03 | -1.9175E-04 | 5.0211E-06 | 2.1726E-06 | 0 |
| 11 | -20 | -3.909E-02 | 2.1082E-02 | -1.1153E-02 | 3.1287E-03 | -4.4755E-04 | 2.6015E-05 |
| 12 | -1 | -1.0741E-01 | 1.2863E-02 | 1.2688E-03 | -2.9055E-04 | -1.2517E-05 | 3.1634E-06 |
| 13 | -3.9904 | -4.9734E-02 | 1.0902E-02 | -1.5554E-03 | 9.2486E-05 | 2.078E-06 | -3.9678E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.95 | mm | 0.0158 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
