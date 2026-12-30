# Miniature camera lens, 5 elements, 3.816 mm, f/1.9

- lens: US9176302B2/table-3
- source: US9176302B2
- example: Table 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.816
- f_number: 1.9
- half_field_deg: 36.35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte, Ltd. from the patent "Imaging lens". It has 5
elements and 10 aspheric surfaces. The focal length is 3.816 mm at f/1.9, with a half field of 36.35
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.12 behind surface 1, as printed in the patent.
- F-number 1.9 (focal length divided by entrance pupil diameter).
- Half field: 36.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.54221 | 0.64 | 1.5441 / 56.12 | element 1, asphere |
| 2 | -12.75467 | 0.05 | air | asphere |
| 3 | 12.90064 | 0.26 | 1.6355 / 23.97 | element 2, asphere |
| 4 | 2.22425 | 0.34 | air | asphere |
| 5 | 33.00891 | 0.37 | 1.5441 / 56.12 | element 3, asphere |
| 6 | -11.00300 | 0.485 | air | asphere |
| 7 | -2.15212 | 0.59 | 1.5441 / 56.12 | element 4, asphere |
| 8 | -0.79044 | 0.055 | air | asphere |
| 9 | 5.76220 | 0.41 | 1.5441 / 56.12 | element 5, asphere |
| 10 | 0.75500 | 0.5 | air | asphere |
| 11 | infinity | 0.3 | 1.5441 / 56.12 | filter or cover glass |
| 12 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.86759 | 1.2023E-02 | -4.6045E-03 | -3.3458E-02 | 4.1005E-02 | 8.8762E-03 | -1.5201E-01 | 1.025E-01 |
| 2 | -454.47 | -4.1819E-02 | -6.7246E-02 | 3.7634E-02 | -5.9607E-02 | 4.9968E-02 | 4.6079E-02 | -4.1423E-02 |
| 3 | 119.43 | -2.4686E-02 | -8.4559E-02 | 1.1848E-01 | -6.3233E-02 | 7.6654E-02 | 1.2097E-02 | -3.1586E-02 |
| 4 | 0.27057 | -6.9241E-03 | 3.1396E-02 | 6.3328E-02 | -7.7813E-02 | 7.9283E-02 | 2.8929E-03 | -1.3551E-02 |
| 5 | -411.6 | -1.2914E-02 | -1.0187E-02 | 1.8485E-02 | 0 | 0 | 0 | 0 |
| 6 | -72.716 | -1.1487E-02 | 1.1134E-02 | 3.742E-03 | 0 | 0 | 0 | 0 |
| 7 | 1.1474 | 7.5871E-03 | -4.0194E-02 | 5.8991E-02 | -1.8543E-02 | -1.2172E-03 | -1.2343E-03 | 5.4304E-04 |
| 8 | -4.2813 | -1.1581E-01 | 4.6431E-02 | -1.5514E-02 | 1.0867E-02 | -1.1005E-03 | -5.2043E-05 | -2.2753E-04 |
| 9 | 5.7526 | -1.2565E-01 | 2.4357E-02 | 3.9315E-04 | -4.7095E-04 | 1.1723E-05 | 1.3332E-05 | -2.9767E-06 |
| 10 | -6.4928 | -6.7052E-02 | 2.0099E-02 | -5.3892E-03 | 7.8402E-04 | -4.1807E-05 | -3.7905E-06 | 4.2913E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.816 | mm | 0.0153 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.35 deg | 2.856 | mm | 0.0571 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
