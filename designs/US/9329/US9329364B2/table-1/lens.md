# Wide-angle lens, 5 elements, 1.5886 mm, f/2.8

- lens: US9329364B2/table-1
- source: US9329364B2
- example: Table 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.5886
- f_number: 2.8
- half_field_deg: 99
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KOLEN CO., LTD. from the patent "Optical lens system". It has 5 elements and 8
aspheric surfaces. The focal length is 1.5886 mm at f/2.8, with a half field of 99 degrees.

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
- Half field: 99 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.4485 | 1 | 1.716 / 53.94 | element 1 |
| 2 | 2.5624 | 1.3482 | air |  |
| 3 | 2.5246 | 0.5 | 1.534 / 55.86 | element 2, asphere |
| 4 | 1.3272 | 1.649 | air | asphere |
| 5 | infinity | 1.0993 | air | stop |
| 6 | 2.5374 | 1.3083 | 1.534 / 55.86 | element 3, asphere |
| 7 | -1.2429 | 0.3902 | air | asphere |
| 8 | -2.8446 | 0.8 | 1.642 / 23.89 | element 4, asphere |
| 9 | 1.6747 | 0.1404 | air | asphere |
| 10 | 3.3460 | 1.9107 | 1.534 / 55.86 | element 5, asphere |
| 11 | -1.8393 | 0.1 | air | asphere |
| 12 | infinity | 0.7 | 1.517 / 64.2 | filter or cover glass |
| 13 | infinity | 1.3297 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0.0717 | -3.28E-02 | -3.5E-03 | -4E-04 | 4E-04 | -1E-04 |
| 4 | -1.5426 | 2.85E-02 | 1.28E-02 | -1.8E-02 | 5.5E-03 | 0 |
| 6 | 0.7941 | -4.17E-02 | -1.554E-01 | 2.79E-01 | -4.209E-01 | 0 |
| 7 | 0.1012 | 5.79E-02 | -5.21E-02 | 4.53E-02 | -2.25E-02 | 0 |
| 8 | 4.7773 | -1.497E-01 | -2.24E-02 | -1.57E-02 | 2.14E-02 | 0 |
| 9 | -5.6588 | -3.76E-02 | 3.1E-03 | 1E-03 | -8E-04 | 0 |
| 10 | -2.2398 | 2.7E-03 | -3.9E-03 | 2.6E-03 | -3E-04 | 0 |
| 11 | -1.0633 | -3.5E-03 | -2E-04 | 1.1E-03 | 5E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.5886 | mm | 0.00635 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Surfaces 12 and 13 stand in the table without a glass. The rays meet at the printed image plane
  only if they are the faces of a filter plate 0.7 mm thick; the index of BK7 is used for it.
- Rays more than about 30 degrees from the axis meet only within about 0.05 mm: the aspheric terms
  have only four decimals, and terms of the 12th order are printed as 0.0000.
