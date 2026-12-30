# Wide-angle lens, 5 elements, 2.79 mm, f/2.6

- lens: US9291801B2/table-4
- source: US9291801B2
- example: TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.79
- f_number: 2.6
- half_field_deg: 85
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 5 elements and 10
aspheric surfaces. The focal length is 2.79 mm at f/2.6, with a half field of 85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 2.6 (focal length divided by entrance pupil diameter).
- Half field: 85 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.607 | 0.6 | 1.535 / 56.1 | element 1, asphere |
| 2 | 17.743 | 0.64 | air | asphere |
| 3 | -181.316 | 0.6 | 1.535 / 56.1 | element 2, asphere |
| 4 | 1.759 | 2.152 | air | asphere |
| 5 | -6.764 | 1.174 | 1.535 / 56.1 | element 3, asphere |
| 6 | -2.383 | 1.259 | air | asphere |
| 7 | infinity | 0.466 | air | stop |
| 8 | 2.631 | 1.556 | 1.535 / 56.1 | element 4, asphere |
| 9 | -1.886 | 0.1 | air | asphere |
| 10 | -1.632 | 0.413 | 1.614 / 26.0 | element 5, asphere |
| 11 | -7.979 | 0.7 | air | asphere |
| 12 | infinity | 0.7 | 1.517 / 64.1 | filter or cover glass |
| 13 | infinity | 1.921 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | -5.65E-03 | 1.29E-04 |
| 2 | 0 | 1.315E-02 | 2.93E-03 |
| 3 | 0 | 3.84E-02 | -3.755E-03 |
| 4 | 0 | 2.571E-03 | -7.844E-03 |
| 5 | 0 | -5.09E-03 | 1.302E-03 |
| 6 | 0 | 6.984E-03 | -3.398E-04 |
| 8 | 0 | 7.993E-03 | -2.742E-04 |
| 9 | 0 | 4.508E-02 | -4.936E-03 |
| 10 | 0 | 7.993E-02 | -4.497E-03 |
| 11 | 0 | 4.021E-02 | 4.511E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.79 | mm | 0.0112 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
