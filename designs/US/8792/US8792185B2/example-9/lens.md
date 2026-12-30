# Wide-angle lens, 5 elements, 2.79 mm, f/2.8

- lens: US8792185B2/example-9
- source: US8792185B2
- example: Example 9, TABLE-US-00025 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.79
- f_number: 2.8
- half_field_deg: 49.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Image lens system". It has 5
elements and 10 aspheric surfaces. The focal length is 2.79 mm at f/2.8, with a half field of 49.7
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 2.8 (focal length divided by entrance pupil diameter).
- Half field: 49.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -74.768 | 0.8 | 1.544 / 55.9 | element 1, asphere |
| 2 | 2.945 | 4.144 | air | asphere |
| 3 | 2.068 | 1 | 1.566 / 61.1 | element 2, asphere |
| 4 | 17.018 | 0.833 | air | asphere |
| 5 | infinity | 0.625 | air | stop |
| 6 | 11.358 | 0.451 | 1.634 / 23.8 | element 3, asphere |
| 7 | 2.372 | 0.102 | air | asphere |
| 8 | 5.881 | 1.802 | 1.566 / 61.1 | element 4, asphere |
| 9 | -1.655 | 0.1 | air | asphere |
| 10 | 1.965 | 0.403 | 1.634 / 23.8 | element 5, asphere |
| 11 | 1.168 | 1.2 | air | asphere |
| 12 | infinity | 0.3 | 1.516 / 64.1 | filter or cover glass |
| 13 | infinity | 0.802 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -60.926 | -1.1758E-04 | -3.2068E-06 | 0 | 0 | 0 | 0 |
| 2 | -0.4121 | -3.0105E-03 | -9.352E-05 | -1.4888E-05 | 0 | 0 | 0 |
| 3 | -0.23156 | -1.3881E-03 | -3.8174E-04 | -3.9258E-04 | -1.2104E-06 | 0 | 0 |
| 4 | 13.042 | 1.6608E-03 | -3.7964E-03 | 1.0437E-03 | -9.9914E-05 | 0 | 0 |
| 6 | 53.471 | -1.3779E-01 | 5.748E-02 | -9.4097E-02 | 8.399E-02 | -2.9337E-02 | -3.0221E-03 |
| 7 | -13.778 | 2.4339E-03 | -3.335E-02 | 2.5463E-02 | -7.9917E-03 | 7.0952E-04 | 0 |
| 8 | 9.9342 | 2.018E-03 | -8.0992E-03 | 2.8737E-03 | -8.0728E-04 | 1.3842E-05 | 0 |
| 9 | -2.4617 | 6.1933E-03 | -1.5833E-02 | 5.6984E-03 | -3.4877E-04 | -2.6727E-04 | 4.8103E-05 |
| 10 | -8.432 | -3.5917E-02 | -4.4755E-04 | 3.233E-03 | -8.7161E-04 | 7.6837E-05 | 0 |
| 11 | -4.1695 | -4.644E-02 | 1.0937E-02 | -1.5504E-03 | 1.0155E-04 | -2.2314E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.79 | mm | 0.0112 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
