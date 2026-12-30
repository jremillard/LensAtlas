# Miniature camera lens, 5 elements, 3.5588 mm, f/2.33

- lens: US9658434B2/table-4
- source: US9658434B2
- example: Table 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.5588
- f_number: 2.33
- half_field_deg: 39.18
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KOLEN CO., LTD. from the patent "Photographic lens optical system". It
has 5 elements and 9 aspheric surfaces. The focal length is 3.5588 mm at f/2.33, with a half field
of 39.18 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- F-number 2.33 (focal length divided by entrance pupil diameter).
- Half field: 39.18 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1817 | air |  |
| 2 | infinity | -0.1817 | air | stop |
| 3 | 1.4035 | 0.5953 | 1.5340 / 55.856 | element 1, asphere |
| 4 | 250.8822 | 0.0685 | air | asphere |
| 5 | infinity | 0.23 | 1.6483 / 22.434 | element 2 |
| 6 | 4.0533 | 0.2583 | air | asphere |
| 7 | -8.3645 | 0.4415 | 1.5340 / 55.856 | element 3, asphere |
| 8 | -2.4314 | 0.1683 | air | asphere |
| 9 | -1.0835 | 0.3791 | 1.5340 / 55.856 | element 4, asphere |
| 10 | -1.2204 | 0.1611 | air | asphere |
| 11 | 3.0000 | 0.8179 | 1.5340 / 55.856 | element 5, asphere |
| 12 | 1.3108 | 0.35 | air | asphere |
| 13 | infinity | 0.21 | 1.5297 / 39.068 | filter or cover glass |
| 14 | infinity | 0.602 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.2562 | -1.8E-03 | 1.38E-02 | -1.418E-01 | 2.358E-01 | -2.737E-01 | 0 | 0 |
| 4 | 0 | -6.8E-02 | -5.62E-02 | -1.126E-01 | 1.49E-01 | -1.375E-01 | 0 | 0 |
| 6 | 11.0564 | 4.19E-02 | 1.154E-01 | -6.72E-02 | 1.424E-01 | 2.97E-02 | 0 | 0 |
| 7 | 0 | -1.252E-01 | -1.58E-02 | 2.03E-02 | 3.61E-02 | 2.498E-01 | 0 | 0 |
| 8 | 0 | 8.6E-03 | -1.283E-01 | 6.12E-02 | 1.59E-02 | 4.67E-02 | 0 | 0 |
| 9 | -6.0153 | 1.09E-02 | 1.87E-02 | -7.93E-02 | 4.31E-02 | 6.7E-03 | 2.15E-02 | -3.49E-02 |
| 10 | -3.2271 | 1.18E-02 | -1.6E-03 | 3.96E-02 | -1.73E-02 | -3.2E-03 | 1.4E-03 | -1E-04 |
| 11 | -42.3752 | -2.132E-01 | 5.52E-02 | -2.9E-03 | -1E-04 | 3E-04 | 1E-04 | 0 |
| 12 | -7.177 | -8.29E-02 | 2.91E-02 | -8.7E-03 | 1.3E-03 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.5588 | mm | 0.0142 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, none, 2, 3, 4,
  5, 6, 7, 8, 9, 10, 11, 12, 13.
