# Wide-angle lens, 3 elements, 1.27 mm, f/2.45

- lens: US8437091B2/example-10
- source: US8437091B2
- example: Example 10, TABLE-US-00028 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.27
- f_number: 2.45
- half_field_deg: 45.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Wide viewing angle optical lens
assembly". It has 3 elements and 6 aspheric surfaces. The focal length is 1.27 mm at f/2.45, with a
half field of 45.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 2.45 (focal length divided by entrance pupil diameter).
- Half field: 45.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.507100 | 2.145 | 1.535 / 56.3 | element 1, asphere |
| 2 | 0.693700 | 0.393 | air | asphere |
| 3 | 1.644800 | 1.952 | 1.634 / 23.8 | element 2, asphere |
| 4 | 1.421740 | 0.425 | air | asphere |
| 5 | infinity | -0.031 | air | stop |
| 6 | 2.024010 | 0.815 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.7574 | 0.5 | air | asphere |
| 8 | infinity | 0.7 | 1.517 / 64.2 | filter or cover glass |
| 9 | infinity | 0.795 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.52736 | -1.74531E-02 | 8.96687E-04 | -2.07961E-05 | 0 | 0 |
| 2 | -1.15811 | -8.65889E-02 | 9.23932E-04 | 1.15769E-03 | 0 | 0 |
| 3 | -1 | -3.75158E-04 | 9.70823E-03 | 2.33549E-03 | -8.56603E-04 | 8.20186E-05 |
| 4 | 7.59335 | 5.29215E-01 | 9.00953E-01 | -2.53915E+00 | 3.93047E+01 | 0 |
| 6 | -54.8167 | 1.07346E+00 | -4.03356E+00 | 2.51012E+01 | -6.57883E+01 | 0 |
| 7 | -1.22 | 2.52E-03 | 0 | 0 | 1.98E+00 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.27 | mm | 0.00926 | printed | TABLE-US-00028 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 1.9 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
