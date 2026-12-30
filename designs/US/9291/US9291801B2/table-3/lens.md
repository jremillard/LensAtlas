# Wide-angle lens, 5 elements, 2.84 mm, f/2.4

- lens: US9291801B2/table-3
- source: US9291801B2
- example: TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.84
- f_number: 2.4
- half_field_deg: 85
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 5 elements and 10
aspheric surfaces. The focal length is 2.84 mm at f/2.4, with a half field of 85 degrees.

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
| 1 | 5.498 | 0.6 | 1.535 / 56.1 | element 1, asphere |
| 2 | 22.066 | 0.606 | air | asphere |
| 3 | 100.433 | 0.6 | 1.535 / 56.1 | element 2, asphere |
| 4 | 1.948 | 2.326 | air | asphere |
| 5 | -7.794 | 1.205 | 1.535 / 56.1 | element 3, asphere |
| 6 | -2.488 | 1.051 | air | asphere |
| 7 | infinity | 0.381 | air | stop |
| 8 | 2.571 | 1.308 | 1.535 / 56.1 | element 4, asphere |
| 9 | -1.929 | 0.1 | air | asphere |
| 10 | -1.596 | 0.346 | 1.614 / 26.0 | element 5, asphere |
| 11 | -6.276 | 0.7 | air | asphere |
| 12 | infinity | 0.7 | 1.517 / 64.1 | filter or cover glass |
| 13 | infinity | 1.552 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | -6.442E-03 | 1.142E-04 |
| 2 | 0 | 1.344E-02 | 6.217E-04 |
| 3 | 0 | 3.626E-02 | -3.623E-03 |
| 4 | 0 | 1.823E-02 | -8.231E-03 |
| 5 | 0 | -7.997E-03 | 4.921E-04 |
| 6 | 0 | 6.233E-03 | -1.225E-04 |
| 8 | 0 | 1.622E-02 | -3.214E-03 |
| 9 | 0 | 3.151E-02 | -3.623E-03 |
| 10 | 0 | 6.891E-02 | 4.085E-03 |
| 11 | 0 | 4.243E-02 | 1.005E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.84 | mm | 0.0114 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
