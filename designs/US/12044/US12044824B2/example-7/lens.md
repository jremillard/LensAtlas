# Telephoto lens, 4 elements, 14.45 mm, f/3

- lens: US12044824B2/example-7
- source: US12044824B2
- example: Example 7, TABLE-US-00018 in text.md
- type: telephoto lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.45
- f_number: 3
- half_field_deg: 7.965
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by an unnamed owner from the patent "Optical lens assembly and photographing
module". It has 4 elements and 8 aspheric surfaces. The focal length is 14.45 mm at f/3, with a half
field of 7.965 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 3 (focal length divided by entrance pupil diameter).
- Half field: 7.965 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.724 | 1.913 | 1.54 / 56 | element 1, asphere |
| 2 | 16.549 | 0.099 | air | asphere |
| 3 | infinity | 0.016 | air | stop |
| 4 | 10.926 | 0.952 | 1.66 / 20.37 | element 2, asphere |
| 5 | 3.687 | 0.459 | air | asphere |
| 6 | 18.213 | 1.243 | 1.54 / 56 | element 3, asphere |
| 7 | 4.980 | 0.436 | air | asphere |
| 8 | -3.393 | 1.341 | 1.66 / 20.37 | element 4, asphere |
| 9 | -3.821 | 1.776 | air | asphere |
| 10 | infinity | 0.21 | 1.52 / 64.20 | filter or cover glass |
| 11 | infinity | 4.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.46871 | 1.4459E-03 | 7.9095E-04 | -3.4051E-04 | 9.2295E-05 | -1.111E-05 | 1.1671E-07 | 0 |
| 2 | 15.051 | -1.1054E-02 | 8.8322E-03 | -3.6825E-03 | 6.1267E-04 | -3.8334E-05 | 1.9404E-07 | 0 |
| 4 | 17.537 | -9.2149E-03 | 1.1551E-02 | -4.1861E-03 | 5.3452E-04 | -2.7072E-07 | -7.3962E-07 | 0 |
| 5 | 0.16928 | 4.4154E-03 | 1.2609E-02 | -3.7576E-03 | 5.9258E-03 | -5.0239E-03 | 1.2513E-03 | 0 |
| 6 | -117.81 | -1.645E-02 | -6.1566E-03 | 1.0979E-02 | -5.1127E-03 | -4.3718E-03 | 3.4951E-03 | -6.7317E-04 |
| 7 | -9.272 | -2.3403E-02 | 7.0157E-03 | -2.0888E-02 | 1.1339E-02 | -2.5955E-03 | 1.262E-03 | -1.9292E-03 |
| 8 | -1.6159 | -3.8835E-02 | -1.8808E-03 | -2.3734E-03 | 1.1325E-03 | -4.3391E-03 | 4.8592E-03 | -3.3415E-03 |
| 9 | 2.2701 | -3.9788E-03 | 6.6173E-04 | 1.1673E-05 | 1.0595E-03 | -2.7232E-05 | -4.4092E-04 | 1.2163E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.45 | mm | 0.357 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.20, 1.544 for 1.54 / 56
  the focal length is 14.48 mm and the rays meet; with the printed ones it is 14.79 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
