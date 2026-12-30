# Wide-angle lens, 6 elements, 2.88 mm, f/1.11

- lens: US12699255B2/table-3
- source: US12699255B2
- example: TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.88
- f_number: 1.11
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by YOKOHAMA LEADING DESIGN LIMITED PARTNERSHIP COMPANY from the patent "Wide-angle
lens". It has 6 elements and 10 aspheric surfaces. The focal length is 2.88 mm at f/1.11, with a
half field of 45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 4. No expected value depends on it.
- F-number 1.11 (focal length divided by entrance pupil diameter).
- Half field: 45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.488 | 0.22 | 1.59 / 29.9 | element 1, asphere |
| 2 | 4.433 | 1.527 | air | asphere |
| 3 | 5.010 | 2.09 | 1.53 / 56.3 | element 2, asphere |
| 4 | infinity | 2.1 | 1.53 / 56.3 | element 3 |
| 5 | -3.760 | 0.042 | air | asphere |
| 6 | 6.892 | 1 | 1.53 / 57.1 | element 4, asphere |
| 7 | -15.705 | 0.024 | air | asphere |
| 8 | 8.549 | 1.047 | 1.53 / 57.1 | element 5, asphere |
| 9 | -7.953 | 1.241 | air | asphere |
| 10 | -3.915 | 0.16 | 1.59 / 29.9 | element 6, asphere |
| 11 | -80.000 | 0.339 | air | asphere |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -6.8E-03 | 2.866E-03 | 7.73E-05 | 7.123E-06 | 6.031E-07 | 2.634E-08 |
| 2 | 0 | 1.055E-03 | -1.805E-03 | -2.578E-05 | 2.924E-05 | 1.28E-06 | -5.736E-07 |
| 3 | -12.648 | -3.775E-03 | -5.179E-03 | -1.526E-03 | -3.977E-04 | -3.727E-05 | 2.297E-05 |
| 5 | -1.584 | -2.705E-03 | -1.024E-03 | -1.38E-04 | 4.881E-06 | 1.706E-05 | 1.073E-05 |
| 6 | 0 | 6.71E-06 | -5.063E-05 | 8.607E-06 | 1.04E-05 | 2.369E-06 | -1.259E-06 |
| 7 | 0 | -7.865E-03 | -4.201E-03 | -5.913E-04 | -6.098E-05 | -7.227E-06 | -2.02E-06 |
| 8 | 0 | 1.689E-05 | -1.348E-04 | 1.128E-04 | 1.191E-06 | -1.15E-05 | 2.256E-06 |
| 9 | 0 | -2.033E-05 | 3.278E-04 | -7.891E-05 | -2.396E-05 | -4.442E-07 | 1.758E-06 |
| 10 | 0.661 | -1.6E-01 | -3.7E-02 | 7.012E-03 | 4.418E-05 | -1.821E-04 | 3.993E-06 |
| 11 | 0.0001 | 9.563E-05 | 5.88E-05 | 5.524E-05 | 4.167E-06 | -4.528E-09 | -1.678E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.88 | mm | 0.0401 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals, so the focal length that follows from the table
  (2.913 mm) can differ a little from the printed one.
- The text only says that the stop is between the lens groups G1 and G2 or G2 and G3. Surface 4 is
  our choice. Rays from the whole field come together best with it.
