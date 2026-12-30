# Miniature camera lens, 5 elements, 3.868 mm

- lens: US10120167B2/embodiment-2
- source: US10120167B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.868
- f_number: not given
- half_field_deg: 36.065
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Optical camera lens". It has
5 elements and 10 aspheric surfaces. The focal length is 3.868 mm, with a half field of 36.065
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.219 in front of surface 1, as printed in the patent.
- Entrance pupil diameter 1.61.
- Half field: 36.065 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.323 | 0.593 | 1.5441 / 56.04 | element 1, asphere |
| 2 | 7.607 | 0.043 | air | asphere |
| 3 | -20.523 | 0.26 | 1.651 / 21.51 | element 2, asphere |
| 4 | 5.828 | 0.331 | air | asphere |
| 5 | -34.179 | 0.141 | 1.651 / 21.51 | element 3, asphere |
| 6 | -142.003 | 0.456 | air | asphere |
| 7 | -4.509 | 0.792 | 1.5441 / 56.04 | element 4, asphere |
| 8 | -1.084 | 0.335 | air | asphere |
| 9 | -3.582 | 0.437 | 1.5441 / 56.04 | element 5, asphere |
| 10 | 1.456 | 0.369 | air | asphere |
| 11 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 12 | infinity | 0.481 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.68619 | 3.1476E-02 | 1.9168E-02 | 1.9784E-02 | -4.612E-02 | -7.0219E-03 | 5.6606E-02 | -7.4717E-02 |
| 2 | 55.964 | -1.6466E-01 | 2.1889E-01 | -1.7406E-01 | -4.4398E-02 | -2.7696E-02 | -3.0246E-02 | -6.6674E-02 |
| 3 | 383.44 | -5.0211E-02 | 3.1963E-01 | -2.6894E-01 | 6.063E-02 | 1.6498E-02 | -2.871E-01 | 2.2443E-01 |
| 4 | 35.098 | 6.4017E-02 | 2.3799E-01 | -2.4458E-01 | -1.9444E-02 | 2.2228E-01 | 5.3083E-01 | -7.1585E-01 |
| 5 | 394.53 | -2.4774E-01 | -3.5853E-02 | 1.5938E-01 | -7.1811E-01 | 2.8371E-01 | 1.6788E+00 | -1.7587E+00 |
| 6 | 115.81 | -1.9796E-01 | -1.8335E-02 | 2.8284E-02 | -8.0247E-02 | -4.2949E-02 | 3.3248E-01 | -2.0316E-01 |
| 7 | 2.1647 | 1.8586E-03 | -7.7907E-03 | 2.7197E-02 | -4.5077E-02 | 2.6487E-02 | -3.1169E-03 | -1.0042E-03 |
| 8 | -3.6274 | -5.9052E-02 | 2.2093E-02 | 2.0914E-02 | -1.4486E-02 | 2.3903E-03 | 4.1949E-04 | -1.3527E-04 |
| 9 | -27.473 | -1.1765E-01 | 4.8419E-02 | -8.739E-03 | 7.6083E-04 | -5.3525E-06 | -3.9634E-06 | 1.6838E-07 |
| 10 | -8.209 | -7.2877E-02 | 2.6435E-02 | -7.0053E-03 | 9.609E-04 | -2.9262E-05 | -8.5791E-06 | 7.8727E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.868 | mm | 0.0526 | printed | text.md |
| bf | paraxial focus from the last surface of the table |  | 0.481 | mm | 0.078 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Stop, field and focal length were added in the second check from the tables and the text of the
  patent. The table gives 3.910 mm with the d line indices; the printed 3.868 mm fits light of about
  550 nm, for which the index is higher, and the printed focal lengths of the lenses differ in the
  same way.
