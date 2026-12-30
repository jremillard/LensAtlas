# Telephoto lens, 7 elements, 16.2 mm, f/2.98

- lens: US11662552B2/table-9
- source: US11662552B2
- example: Table 9, TABLE-US-00009 in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.2
- f_number: 2.98
- half_field_deg: 10.15
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 7 elements and 10 aspheric surfaces. The focal length is 16.2 mm at f/2.98, with a half field of
10.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 2.98 (focal length divided by entrance pupil diameter).
- Half field: 10.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.5167 / 64.17 | element 1 |
| 2 | infinity | 2 | 1.5167 / 64.17 | element 2 |
| 3 | infinity | 1 | air |  |
| 4 | 4.0028904 | 2.311302 | 1.5370 / 55.65 | element 3, asphere |
| 5 | -5.731393 | 0.03 | air | asphere |
| 6 | -8.423958 | 0.45 | 1.6210 / 25.96 | element 4, asphere |
| 7 | 5.3571097 | 1.193897 | air | asphere |
| 8 | 6.8122096 | 0.730352 | 1.6790 / 19.24 | element 5, asphere |
| 9 | -10.56266 | 0.03 | air | asphere |
| 10 | -12.19519 | 0.45 | 1.6210 / 25.96 | element 6, asphere |
| 11 | 5.2128762 | 2.537843 | air | asphere |
| 12 | 16.062368 | 0.45 | 1.5470 / 56.11 | element 7, asphere |
| 13 | 8.9201916 | 0.108879 | air | asphere |
| 14 | infinity | 0.11 | air |  |
| 15 | infinity | 5.797727 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -0.702 | 7.54E-04 | 9.1E-05 | -1.52E-07 | 1E-06 | 9.92E-09 |
| 5 | 0 | 3.25E-03 | 1.08E-04 | 5E-06 | -2E-06 | 1.34E-07 |
| 6 | 0 | -4.56E-03 | 8.5E-04 | -5.7E-05 | 3E-06 | -1.02E-07 |
| 7 | 0 | -8.87E-03 | 5.02E-04 | -1.38E-04 | 3.1E-05 | -1E-06 |
| 8 | 0 | -8.73E-03 | 9.33E-04 | -3.23E-04 | -4.8E-05 | 7E-06 |
| 9 | 0 | -1.13E-02 | 1.93E-03 | -4E-04 | 1.6E-05 | 3.81E-08 |
| 10 | 0 | -1.14E-02 | 2.52E-04 | 8.12E-04 | -1.78E-04 | 1.5E-05 |
| 11 | 0 | -1.08E-02 | 3.29E-04 | 7.71E-04 | -2.2E-04 | 2.1E-05 |
| 12 | 0 | -4.46E-02 | 1.1E-03 | 4.91E-04 | -1.38E-04 | 4.49E-07 |
| 13 | 0 | -4.17E-02 | 3.28E-03 | 1.25E-04 | -1.04E-04 | 8E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.2 | mm | 0.0648 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 9 micrometers (rms). Rays at the edge of
  the full aperture do not meet: the aspheric terms are printed with few digits or the aperture is
  smaller in use.
