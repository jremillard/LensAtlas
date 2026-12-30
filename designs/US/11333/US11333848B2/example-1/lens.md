# Miniature camera lens, 4 elements, 3.64 mm, f/2.27

- lens: US11333848B2/example-1
- source: US11333848B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.64
- f_number: 2.27
- half_field_deg: 38.28
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Four-piece optical lens
system". It has 4 elements and 8 aspheric surfaces. The focal length is 3.64 mm at f/2.27, with a
half field of 38.28 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.27 (focal length divided by entrance pupil diameter).
- Half field: 38.28 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.24 | air | stop |
| 2 | 1.371 | 0.662 | 1.54 / 56 | element 1, asphere |
| 3 | 12.883 | 0.065 | air | asphere |
| 4 | -9.972 | 0.241 | 1.66 / 20.37 | element 2, asphere |
| 5 | 14.010 | 0.483 | air | asphere |
| 6 | -2.344 | 0.89 | 1.54 / 56 | element 3, asphere |
| 7 | -1.346 | 0.559 | air | asphere |
| 8 | 3.570 | 0.357 | 1.54 / 56 | element 4, asphere |
| 9 | 1.095 | 0.404 | air | asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 11 | infinity | 0.435 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.092179 | -2.9901E-03 | 1.7813E-02 | -1.8582E-02 | -8.4551E-02 | 1.3257E-01 | -1.0413E-01 | -4.2071E-02 |
| 3 | 111.32 | -4.8797E-02 | 1.2762E-02 | -9.9384E-01 | 1.9751E+00 | -1.6611E+00 | 4.2224E-01 | 1.0812E-01 |
| 4 | 39.02 | 7.8836E-02 | -1.9926E-02 | -6.9159E-01 | 1.3824E+00 | -9.816E-01 | 1.2117E-01 | 1.978E-01 |
| 5 | -134.47 | 1.6171E-01 | 9.5528E-02 | -4.9759E-01 | 1.5375E+00 | -2.0471E+00 | 1.2366E+00 | -4.7843E-02 |
| 6 | 4.8225 | -7.805E-03 | -7.5917E-02 | 1.5086E-01 | -1.9908E-02 | -1.047E-01 | 8.432E-02 | 2.6935E-02 |
| 7 | -0.53176 | -1.2337E-04 | -1.4999E-03 | 2.367E-02 | -2.7448E-02 | 2.6314E-02 | -6.5682E-03 | -2.925E-04 |
| 8 | -154 | -3.3399E-01 | 2.0268E-01 | -6.6661E-02 | 1.351E-02 | -1.5599E-03 | 8.015E-05 | -3.838E-07 |
| 9 | -8.0589 | -1.4821E-01 | 7.3743E-02 | -2.4931E-02 | 5.2292E-03 | -6.3153E-04 | 3.3436E-05 | -8.222E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.64 | mm | 0.0702 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 56 the
  focal length is 3.65 mm and the rays meet; with the printed ones it is 3.702 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
