# Camera lens, 4 elements, 6.82 mm, f/1.8

- lens: US10295799B2/example-10
- source: US10295799B2
- example: Example 10, TABLE-US-00019 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.82
- f_number: 1.8
- half_field_deg: 25.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NANCHANG O-FILM OPTICAL-ELECTRONIC TECH CO., LTD. from the patent "Imaging lens and
imaging apparatus". It has 4 elements and 5 aspheric surfaces. The focal length is 6.82 mm at f/1.8,
with a half field of 25.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.5642 | 3 | 1.90366 / 31.31 | element 1 |
| 2 | infinity | 0.45 | air |  |
| 3 | -4.7919 | 0.8 | 1.6336 / 23.61 | element 2, asphere |
| 4 | 4.0654 | 0.3 | air | asphere |
| 5 | infinity | 0.7 | air | stop |
| 6 | -19.4015 | 2 | 1.53114 / 55.44 | element 3, asphere |
| 7 | -8.1278 | 0.1 | air | asphere |
| 8 | 2.7865 | 2 | 1.53114 / 55.44 | element 4, asphere |
| 9 | -45.6663 | 1.2 | air |  |
| 10 | infinity | 1 | 1.5168 / 64.2 |  |
| 11 | infinity | 2.9413 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 2.2741981E-03 | 1.3529127E-03 | 1.8968717E-03 | -2.9727994E-04 | -8.6087094E-05 | -1.1924552E-05 | 0 |
| 4 | -1 | 2.6350969E-02 | -7.3511189E-02 | 1.2205444E-01 | -1.1383144E-01 | 5.7552233E-02 | -1.2213049E-02 | 0 |
| 6 | -1 | -7.8227922E-03 | 4.4374492E-02 | -1.2755063E-01 | 1.3562182E-01 | -6.6336357E-02 | 8.3035755E-03 | 6.6410533E-04 |
| 7 | -1 | -9.6310903E-02 | 3.8811439E-02 | -1.9245687E-02 | 2.0570617E-02 | -1.4116293E-02 | 3.1864261E-03 | 4.178944E-05 |
| 8 | 0.1600226 | -8.35984E-02 | 7.4248377E-03 | 2.6084207E-02 | -1.6676168E-02 | 2.202028E-03 | 2.6915348E-04 | 5.7634076E-05 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6 | 7.1255516E-04 | 3.357109E-04 | 7.0920147E-06 | -6.461786E-05 | -6.7679486E-05 | -3.0328317E-05 | 1.6042375E-05 |
| 7 | 1.9122695E-05 | -6.4046648E-06 | -6.7087024E-06 | -3.3798146E-06 | -2.4801159E-06 | -3.7190907E-07 | -2.7198465E-07 |
| 8 | -9.7119742E-07 | -2.043889E-05 | 0 | 0 | 0 | 0 | 0 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 |
| 6 | -1.113927E-05 | 4.1188865E-06 | 4.7292792E-06 | -2.0784203E-06 |
| 7 | 4.5766857E-07 | 7.8968951E-08 | 4.1901801E-08 | -3.7384941E-08 |
| 8 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.82 | mm | 0.0273 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
