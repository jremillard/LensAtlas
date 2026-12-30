# Miniature camera lens, 5 elements, 4.13 mm, f/2.2

- lens: US8743484B2/example-4
- source: US8743484B2
- example: Example 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.13
- f_number: 2.2
- half_field_deg: 35.75
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Newmax Technology Co., Ltd. from the patent "Five-piece optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 4.13 mm at f/2.2, with a
half field of 35.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2.2 (focal length divided by entrance pupil diameter).
- Half field: 35.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.404268 | 0.633157 | 1.535 / 56 | element 1, asphere |
| 2 | -20.3075 | 0.065565 | air | asphere |
| 3 | infinity | 0.04781 | air | stop |
| 4 | -9.41436 | 0.236474 | 1.632 / 23 | element 2, asphere |
| 5 | 3.536815 | 0.350823 | air | asphere |
| 6 | -17.3117 | 0.326268 | 1.632 / 23 | element 3, asphere |
| 7 | -11.9557 | 0.32006 | air | asphere |
| 8 | -1.86311 | 0.78298 | 1.535 / 56 | element 4, asphere |
| 9 | -1.06311 | 0.293306 | air | asphere |
| 10 | 4.742773 | 0.439353 | 1.535 / 56 | element 5, asphere |
| 11 | 1.260459 | 0.432498 | air | asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.167336 | filter or cover glass |
| 13 | infinity | 0.790859 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1.33169 | 5.5605E-02 | 8.3407E-02 | -1.1663E-01 | 1.12649E-01 | -1.969E-02 |
| 2 | 419.5454 | 1.64087E-01 | -3.0518E-01 | 6.01584E-01 | -6.1699E-01 | 2.4602E-01 |
| 4 | 102.2433 | 2.83172E-01 | -4.3211E-01 | 5.02069E-01 | -2.4476E-01 | -2.826E-02 |
| 5 | 13.07666 | 1.64354E-01 | -1.9851E-01 | 9.24E-02 | 1.43403E-01 | -1.3529E-01 |
| 6 | 0 | -5.233E-02 | -1.93E-03 | -1.973E-02 | -2.135E-02 | 2.2495E-02 |
| 7 | 0 | -1.3E-02 | 5.104E-03 | 8.838E-03 | 1.294E-03 | -3.81E-03 |
| 8 | -0.5149 | 2.9173E-02 | -1.49E-01 | 1.67561E-01 | -4.388E-02 | 0 |
| 9 | -0.53573 | 1.11875E-01 | -4.802E-02 | -4.44E-03 | 2.1025E-02 | -2.52E-03 |
| 10 | -200 | -1.1038E-01 | 2.2367E-02 | -4.9E-05 | -2.11E-04 | 1.81E-06 |
| 11 | -8.97719 | -7.827E-02 | 1.7472E-02 | -3.62E-03 | 3.52E-04 | -1.01E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.13 | mm | 0.0165 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
