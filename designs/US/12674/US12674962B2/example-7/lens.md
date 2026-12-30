# Wide-angle lens, 4 elements, 1.77 mm, f/2.07

- lens: US12674962B2/example-7
- source: US12674962B2
- example: Example 7, TABLE-US-00027 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.77
- f_number: 2.07
- half_field_deg: 46.38
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Optical lens assembly and
photographing module". It has 4 elements and 8 aspheric surfaces. The focal length is 1.77 mm at
f/2.07, with a half field of 46.38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.07 (focal length divided by entrance pupil diameter).
- Half field: 46.38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.087 | air | stop |
| 2 | 0.796 | 0.243 | 1.54 / 55.99 | element 1, asphere |
| 3 | 1.912 | 0.214 | air | asphere |
| 4 | 8.200 | 0.139 | 1.67 / 19.24 | element 2, asphere |
| 5 | 9.051 | 0.167 | air | asphere |
| 6 | -1.036 | 0.276 | 1.54 / 55.99 | element 3, asphere |
| 7 | -0.537 | 0.157 | air | asphere |
| 8 | 1.030 | 0.215 | 1.54 / 55.99 | element 4, asphere |
| 9 | 0.453 | 0.513 | air | asphere |
| 10 | infinity | 0.145 | 1.52 / 64.17 | filter or cover glass |
| 11 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.02116 | -4.3168E-01 | 1.5053E+01 | -2.0978E+02 | 2.7513E+02 | 2.5474E+04 | -3.1544E+05 | 1.7121E+06 | -4.5295E+06 | 4.7312E+06 |
| 3 | 10.636 | -2.6605E-01 | 5.4213E+00 | -1.5201E+02 | 6.4702E+02 | 1.6685E+04 | -2.5343E+05 | 1.4795E+06 | -4.0423E+06 | 4.2574E+06 |
| 4 | 21.017 | 3.2423E-01 | -2.8143E+01 | 3.5471E+02 | -3.9564E+03 | 3.9125E+04 | -2.8928E+05 | 1.3403E+06 | -3.3506E+06 | 3.4161E+06 |
| 5 | -27.71 | 6.8507E-01 | -1.0712E+01 | -4.179E+01 | 1.6E+03 | -1.536E+04 | 7.865E+04 | -2.3232E+05 | 3.8105E+05 | -2.7061E+05 |
| 6 | -7.0254 | -8.5372E-01 | 4.9716E+01 | -8.1437E+02 | 7.2237E+03 | -3.8583E+04 | 1.2667E+05 | -2.5012E+05 | 2.73E+05 | -1.2687E+05 |
| 7 | -1.1318 | -3.4661E-01 | 3.6096E+01 | -4.5376E+02 | 3.0284E+03 | -1.2003E+04 | 2.927E+04 | -4.3128E+04 | 3.5211E+04 | -1.2229E+04 |
| 8 | -30.832 | 2.002E-01 | -8.2065E+00 | 3.5879E+01 | -8.4132E+01 | 1.1956E+02 | -1.0481E+02 | 5.5362E+01 | -1.6166E+01 | 2.0053E+00 |
| 9 | -4.8413 | -7.7753E-01 | 7.9652E-01 | -9.1785E-02 | -6.5444E-01 | 5.2397E-03 | 1.2353E+00 | -1.3576E+00 | 6.0451E-01 | -1.0014E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.77 | mm | 0.029 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.17, 1.544 for 1.54 /
  55.99, 1.671 for 1.67 / 19.24 the focal length is 1.776 mm and the rays meet; with the printed
  ones it is 1.793 mm. These finer indices are those of common plastics and glasses with the same
  Abbe number, our choice.
