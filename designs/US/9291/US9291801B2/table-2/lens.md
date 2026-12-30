# Wide-angle lens, 5 elements, 3.37 mm, f/2.5

- lens: US9291801B2/table-2
- source: US9291801B2
- example: TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.37
- f_number: 2.5
- half_field_deg: 69
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 5 elements and 10
aspheric surfaces. The focal length is 3.37 mm at f/2.5, with a half field of 69 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 2.5 (focal length divided by entrance pupil diameter).
- Half field: 69 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.888 | 0.648 | 1.535 / 56.1 | element 1, asphere |
| 2 | -1042.209 | 1.877 | air | asphere |
| 3 | 15.994 | 0.6 | 1.535 / 56.1 | element 2, asphere |
| 4 | 1.995 | 1.682 | air | asphere |
| 5 | -5.093 | 0.69 | 1.535 / 56.1 | element 3, asphere |
| 6 | -2.844 | 1.544 | air | asphere |
| 7 | infinity | 0.544 | air | stop |
| 8 | 2.200 | 1.434 | 1.535 / 56.1 | element 4, asphere |
| 9 | -1.585 | 0.1 | air | asphere |
| 10 | -1.454 | 0.346 | 1.614 / 26.0 | element 5, asphere |
| 11 | -2.775 | 0.7 | air | asphere |
| 12 | infinity | 0.7 | 1.517 / 64.1 | filter or cover glass |
| 13 | infinity | 0.556 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | -3.257E-03 | -1.093E-04 |
| 2 | 0 | 3.64E-03 | 3.788E-04 |
| 3 | 0 | 3.108E-02 | -2.436E-03 |
| 4 | 0 | -1.158E-03 | -4.964E-03 |
| 5 | 0 | 2.471E-02 | 1.187E-04 |
| 6 | 0 | 3.732E-02 | -4.911E-03 |
| 8 | 0 | -2.744E-02 | 1.062E-02 |
| 9 | 0 | -9.543E-02 | 5.957E-02 |
| 10 | 0 | -1.093E-02 | 1.315E-02 |
| 11 | 0 | 6.936E-02 | -2.13E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.37 | mm | 0.0135 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
