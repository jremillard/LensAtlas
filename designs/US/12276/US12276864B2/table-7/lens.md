# Miniature camera lens, 6 elements, 7.5 mm, f/2.44

- lens: US12276864B2/table-7
- source: US12276864B2
- example: Table 4a, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.5
- f_number: 2.44
- half_field_deg: 15.01
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by JIANGXI JINGCHAO OPTICAL CO., LTD. from the patent "Optical system, lens
module, and terminal device". It has 6 elements and 12 aspheric surfaces. The focal length is 7.5 mm
at f/2.44, with a half field of 15.01 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.729 behind surface 1, as printed in the patent.
- F-number 2.44 (focal length divided by entrance pupil diameter).
- Half field: 15.01 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.875 | 1.236 | 1.54 / 56.14 | element 1, asphere |
| 2 | -15.418 | 0.033 | air | asphere |
| 3 | 12.469 | 0.23 | 1.66 / 20.35 | element 2, asphere |
| 4 | 3.746 | 0.246 | air | asphere |
| 5 | 7.572 | 0.23 | 1.64 / 23.54 | element 3, asphere |
| 6 | 4.306 | 1.107 | air | asphere |
| 7 | 14.658 | 0.267 | 1.54 / 56.14 | element 4, asphere |
| 8 | 2.864 | 1.075 | air | asphere |
| 9 | -4.525 | 0.587 | 1.64 / 23.54 | element 5, asphere |
| 10 | -4.525 | 0.03 | air | asphere |
| 11 | -25.024 | 0.518 | 1.54 / 56.14 | element 6, asphere |
| 12 | 49.959 | 0.38 | air | asphere |
| 13 | infinity | 0.11 | air |  |
| 14 | infinity | 0.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.722 | 3.363E-02 | -1.134E-02 | 3.511E-02 | -5.763E-02 | 5.913E-02 | -3.772E-02 | 1.456E-02 | -3.12E-03 | 2.8E-04 |
| 2 | -8.224 | -9.651E-02 | 2.771E-01 | -4.272E-01 | 4.893E-01 | -4.261E-01 | 2.588E-01 | -1.001E-01 | 2.186E-02 | -2.04E-03 |
| 3 | -14.48 | -1.271E-01 | 2.81E-01 | -3.962E-01 | 5.133E-01 | -5.534E-01 | 4.086E-01 | -1.817E-01 | 4.324E-02 | -4.16E-03 |
| 4 | 4.656 | -6.296E-02 | 1.821E-01 | -7.247E-01 | 2.334E+00 | -4.565E+00 | 5.544E+00 | -4.125E+00 | 1.742E+00 | -3.216E-01 |
| 5 | 0.9066 | -8.102E-02 | 2.303E-01 | -9.19E-01 | 2.944E+00 | -5.787E+00 | 7.108E+00 | -5.368E+00 | 2.295E+00 | -4.303E-01 |
| 6 | -13.13 | -7.446E-02 | 2.117E-01 | -7.313E-01 | 2.227E+00 | -4.224E+00 | 4.928E+00 | -3.445E+00 | 1.31E+00 | -2.091E-01 |
| 7 | 0.1947 | -2.501E-01 | 9.028E-02 | 4.611E-01 | -1.698E+00 | 3.634E+00 | -4.935E+00 | 4.014E+00 | -1.784E+00 | 3.292E-01 |
| 8 | -5.542 | -1.762E-01 | 1.992E-01 | 2.84E-03 | -1.948E-01 | 3.624E-01 | -3.861E-01 | 2.219E-01 | -6.54E-02 | 8.05E-03 |
| 9 | -13.63 | -5.98E-03 | -6.885E-02 | 1.896E-01 | -3.24E-01 | 3.162E-01 | -1.793E-01 | 5.979E-02 | -1.097E-02 | 8.6E-04 |
| 10 | -2.303 | 9.058E-02 | -4.749E-01 | 7.342E-01 | -6.912E-01 | 4.179E-01 | -1.616E-01 | 3.894E-02 | -5.36E-03 | 3.2E-04 |
| 11 | 7.855 | 4.068E-02 | -5.016E-01 | 6.667E-01 | -4.663E-01 | 2.057E-01 | -5.875E-02 | 1.052E-02 | -1.07E-03 | 5E-05 |
| 12 | -11.38 | -8.159E-02 | -1.176E-02 | -1.588E-02 | 6.34E-02 | -5.131E-02 | 2.032E-02 | -4.47E-03 | 5.3E-04 | -3E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.5 | mm | 0.24 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.544 for 1.54 / 56.14, 1.639 for 1.64 /
  23.54, 1.661 for 1.66 / 20.35 the focal length is 7.499 mm and the rays meet; with the printed
  ones it is 7.681 mm. These finer indices are those of common plastics and glasses with the same
  Abbe number, our choice.
- Rays in the inner 85 percent of the aperture meet within 8.7 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
