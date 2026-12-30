# Wide-angle lens, 5 elements, 2.87 mm, f/2.4

- lens: US9291801B2/table-1
- source: US9291801B2
- example: TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.87
- f_number: 2.4
- half_field_deg: 85
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 5 elements and 10
aspheric surfaces. The focal length is 2.87 mm at f/2.4, with a half field of 85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 2.4 (focal length divided by entrance pupil diameter).
- Half field: 85 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.927 | 0.6 | 1.535 / 56.1 | element 1, asphere |
| 2 | -372.607 | 0.496 | air | asphere |
| 3 | 96.016 | 0.6 | 1.535 / 56.1 | element 2, asphere |
| 4 | 1.854 | 1.979 | air | asphere |
| 5 | -6.174 | 1.293 | 1.535 / 56.1 | element 3, asphere |
| 6 | -2.498 | 0.84 | air | asphere |
| 7 | infinity | 0.346 | air | stop |
| 8 | 2.512 | 1.442 | 1.535 / 56.1 | element 4, asphere |
| 9 | -1.879 | 0.1 | air | asphere |
| 10 | -1.553 | 0.348 | 1.614 / 26.0 | element 5, asphere |
| 11 | -5.309 | 0.7 | air | asphere |
| 12 | infinity | 0.7 | 1.517 / 64.1 | filter or cover glass |
| 13 | infinity | 1.523 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | -6.713E-03 | 1.51E-04 |
| 2 | 0 | 1.667E-02 | 4.431E-04 |
| 3 | 0 | 3.703E-02 | -3.694E-03 |
| 4 | 0 | 1.016E-02 | -8.772E-03 |
| 5 | 0 | -6.026E-03 | 5.57E-04 |
| 6 | 0 | 8.672E-03 | -8.222E-04 |
| 8 | 0 | 1.542E-02 | -3.746E-03 |
| 9 | 0 | 3.297E-02 | -4.211E-03 |
| 10 | 0 | 6.873E-02 | 7.125E-03 |
| 11 | 0 | 3.874E-02 | 1.252E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.87 | mm | 0.0115 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
