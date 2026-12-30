# Telephoto lens, 7 elements, 15.6 mm, f/2.87

- lens: US11662552B2/table-5
- source: US11662552B2
- example: Table 5, TABLE-US-00005 in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.6
- f_number: 2.87
- half_field_deg: 10.55
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 7 elements and 10 aspheric surfaces. The focal length is 15.6 mm at f/2.87, with a half field of
10.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 2.87 (focal length divided by entrance pupil diameter).
- Half field: 10.55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.25 | 1.5167 / 64.17 | element 1 |
| 2 | infinity | 2.25 | 1.5167 / 64.17 | element 2 |
| 3 | infinity | 1 | air |  |
| 4 | 3.8431725 | 2.022982 | 1.5370 / 55.65 | element 3, asphere |
| 5 | -8.382301 | 0.037431 | air | asphere |
| 6 | -27.19506 | 0.967253 | 1.6210 / 25.96 | element 4, asphere |
| 7 | 3.1050234 | 0.784945 | air | asphere |
| 8 | 4.7537732 | 0.771871 | 1.6790 / 19.24 | element 5, asphere |
| 9 | -50.87882 | 0.038269 | air | asphere |
| 10 | 14.520609 | 0.45 | 1.6210 / 25.96 | element 6, asphere |
| 11 | 2.878257 | 1.576073 | air | asphere |
| 12 | 4.0295198 | 0.535141 | 1.5470 / 56.11 | element 7, asphere |
| 13 | 5.5923437 | 1.657499 | air | asphere |
| 14 | infinity | 0.11 | air |  |
| 15 | infinity | 5.548538 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -0.622 | 1.05E-03 | 9.7E-05 | -3.28E-07 | 1E-06 | -3.04E-08 |
| 5 | 0 | 2.81E-03 | -1E-06 | 3.82E-07 | -2E-06 | 1.19E-07 |
| 6 | 0 | -5.66E-03 | 7.69E-04 | -6.1E-05 | 3E-06 | -1.42E-08 |
| 7 | 0 | -1.13E-02 | 6.58E-04 | -2.07E-04 | 5.7E-05 | -3E-06 |
| 8 | 0 | -8.52E-03 | 1.48E-03 | -1.89E-04 | -1.7E-05 | 9E-06 |
| 9 | 0 | -1.14E-02 | 2.43E-03 | -3.78E-04 | 5E-06 | 5E-06 |
| 10 | 0 | -1.11E-02 | -1.9E-05 | 7.37E-04 | -1.93E-04 | 1.2E-05 |
| 11 | 0 | -1.43E-02 | 1.16E-03 | 8.73E-04 | -1.35E-04 | -8E-06 |
| 12 | 0 | -1.7E-02 | 1.38E-03 | 3.83E-04 | 1.2E-05 | -3E-06 |
| 13 | 0 | -1.42E-02 | 7.24E-04 | 4.82E-04 | -6.5E-05 | 1.3E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.6 | mm | 0.0624 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 4.9 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
