# Telephoto lens, 6 elements, 2.66 mm, f/2.2

- lens: US11442247B2/table-3
- source: US11442247B2
- example: Table 3, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.66
- f_number: 2.2
- half_field_deg: 55
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 6
elements and 11 aspheric surfaces. The focal length is 2.66 mm at f/2.2, with a half field of 55
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- F-number 2.2 (focal length divided by entrance pupil diameter).
- Half field: 55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.000 | 0.295 | 1.5371 / 59.7 | element 1 |
| 2 | 4.007 | 0.462 | air | asphere |
| 3 | infinity | 0 | air |  |
| 4 | 10.906 | 0.564 | 1.5371 / 59.7 | element 2, asphere |
| 5 | -1.851 | 0.027 | air | asphere |
| 6 | 6.504 | 0.554 | 1.5371 / 59.7 | element 3, asphere |
| 7 | -1.405 | 0.029 | air | asphere |
| 8 | -16.734 | 0.25 | 1.6689 / 21.9 | element 4, asphere |
| 9 | 2.500 | 0.604 | air | asphere |
| 10 | 2.163 | 0.25 | 1.5371 / 59.7 | element 5, asphere |
| 11 | 2.143 | 0.282 | air | asphere |
| 12 | 19.465 | 0.25 | 1.6689 / 21.9 | element 6, asphere |
| 13 | 2.059 | 0.16 | air | asphere |
| 14 | infinity | 0.21 | 1.5187 / 64.0 | filter or cover glass |
| 15 | infinity | 0.467 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.272E-01 | 1.085E-01 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | 5.752E-02 | -2.163E-01 | 1.711E-01 | -7.241E-01 | 0 | 0 | 0 |
| 5 | 0 | -5.608E-02 | -5.231E-01 | 1.099E+00 | -9.814E-01 | 0 | 0 | 0 |
| 6 | 0 | -2.803E-01 | -5.734E-01 | 1.114E+00 | -4.05E-01 | 0 | 0 | 0 |
| 7 | 0 | -1.824E-01 | 2.425E-01 | -2.83E-01 | 2.515E-01 | 0 | 0 | 0 |
| 8 | 0 | 1.537E-01 | 3.826E-02 | -1.57E-01 | 5.545E-02 | 0 | 0 | 0 |
| 9 | 0 | 2.463E-01 | -1.849E-01 | -7.733E-02 | 1.6E-01 | -9.253E-02 | 2.587E-02 | -3.029E-03 |
| 10 | 0 | -2.396E-01 | 1.424E-01 | -2.598E-01 | 3.013E-01 | -1.833E-01 | 5.917E-02 | -8.148E-03 |
| 11 | 0 | -1.71E-02 | -1.611E-01 | 1.23E-01 | -3.237E-02 | -7.528E-03 | 5.101E-03 | -6.493E-04 |
| 12 | 0 | -2.771E-03 | -5.158E-02 | 6.045E-02 | -2.197E-02 | -2.753E-03 | 2.858E-03 | -3.947E-04 |
| 13 | 0 | -2.035E-01 | 6.654E-02 | -1.453E-02 | 1.114E-03 | -5.971E-04 | 2.974E-04 | -3.965E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.66 | mm | 0.0106 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 0.52 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
