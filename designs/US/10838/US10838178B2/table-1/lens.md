# Miniature camera lens, 6 elements, 1.048 mm, f/2.05

- lens: US10838178B2/table-1
- source: US10838178B2
- example: Table 1-1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.048
- f_number: 2.05
- half_field_deg: 88
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Sony Corporation from the patent "Imaging lens". It has 6 elements and 10
aspheric surfaces. The focal length is 1.048 mm at f/2.05, with a half field of 88 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 2.05 (focal length divided by entrance pupil diameter).
- Half field: 88 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.600 | 1.3 | 1.589 / 61.3 | element 1 |
| 2 | 3.728 | 1.219 | air |  |
| 3 | 150.536 | 0.8 | 1.544 / 55.5 | element 2, asphere |
| 4 | 1.501 | 1.219 | air | asphere |
| 5 | -3.581 | 1.5 | 1.64 / 23.5 | element 3, asphere |
| 6 | -2.577 | 0.475 | air | asphere |
| 7 | infinity | 0.635 | air | stop |
| 8 | 2.208 | 1.25 | 1.544 / 55.5 | element 4, asphere |
| 9 | -1.606 | 0.147 | air | asphere |
| 10 | -1.959 | 0.7 | 1.64 / 23.5 | element 5, asphere |
| 11 | 2.710 | 0.115 | air | asphere |
| 12 | 2.691 | 1.25 | 1.544 / 55.5 | element 6, asphere |
| 13 | -1.901 | 0.67 | air | asphere |
| 14 | infinity | 1 | 1.5168 / 64.2 | filter or cover glass |
| 15 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.5337E-02 | -3.9612E-03 | 1.7028E-04 | 7.7648E-06 |
| 4 | 0 | -1.7847E-02 | 2.3363E-02 | -2.0352E-02 | -4.556E-04 |
| 5 | 0 | -4.9349E-02 | -6.3288E-03 | 1.0901E-02 | -2.5169E-03 |
| 6 | 0 | -2.3074E-02 | 2.3302E-02 | -1.1656E-02 | 2.6173E-03 |
| 8 | 0 | -1.8412E-02 | -2.0419E-03 | 5.3346E-03 | -4.6833E-03 |
| 9 | 0 | 3.9091E-02 | -3.031E-03 | 1.9674E-03 | -2.0242E-04 |
| 10 | 0 | -1.7708E-02 | 2.1824E-02 | -2.7829E-02 | 1.0107E-02 |
| 11 | 0 | -1.3145E-02 | -4.5882E-03 | 2.5473E-04 | -3.0241E-04 |
| 12 | 0 | -1.4777E-03 | 2.3169E-03 | -3.2644E-05 | 2.2501E-04 |
| 13 | 0 | 5.9591E-02 | 1.6109E-02 | -2.8316E-03 | 1.4747E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.048 | mm | 0.00419 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: A6 of surface 8 is -2.0419E-03, the patent text has -2.0419E-02. Only so do
  the rays of the whole field meet; example 2 has -9.9704E-04 there.
- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
