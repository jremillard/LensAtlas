# Miniature camera lens, 6 elements, 4.3429 mm, f/1.8

- lens: US9618725B2/table-3
- source: US9618725B2
- example: Table 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.3429
- f_number: 1.8
- half_field_deg: 37.85
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Imaging lens assembly". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.3429 mm at f/1.8, with a half field
of 37.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 1.8 (focal length divided by entrance pupil diameter).
- Half field: 37.85 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.71056 | 0.79 | 1.5441 / 56.12 | element 1, asphere |
| 2 | -50.86334 | 0.03 | air | asphere |
| 3 | infinity | 0.015 | air | stop |
| 4 | 12.47239 | 0.225 | 1.6510 / 21.51 | element 2, asphere |
| 5 | 2.95117 | 0.42 | air | asphere |
| 6 | -5.00427 | 0.225 | 1.6510 / 21.51 | element 3, asphere |
| 7 | -5.87825 | 0.05 | air | asphere |
| 8 | 12.08679 | 0.465 | 1.5441 / 56.12 | element 4, asphere |
| 9 | 62.44572 | 0.44 | air | asphere |
| 10 | -4.65373 | 0.52 | 1.5441 / 56.12 | element 5, asphere |
| 11 | -1.23157 | 0.42 | air | asphere |
| 12 | -2.86555 | 0.32 | 1.5441 / 56.12 | element 6, asphere |
| 13 | 2.14699 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | filter or cover glass |
| 15 | infinity | 0.44 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.47056 | 4.8633E-03 | 2.0019E-02 | -1.3072E-02 | -1.7521E-03 | 5.1796E-03 | 5.18E-04 | -1.4941E-03 |
| 2 | -9335.2 | 1.6985E-02 | -3.931E-03 | 7.404E-03 | -1.5839E-02 | -2.8569E-03 | 1.3301E-02 | -5.4005E-03 |
| 4 | 46.031 | 1.7888E-04 | 6.7971E-03 | 1.7546E-02 | -3.9179E-02 | 4.2183E-03 | 3.8115E-02 | -1.9859E-02 |
| 5 | -1.1777 | -3.0121E-03 | 2.2202E-03 | 2.9544E-02 | -1.0539E-02 | -2.8319E-02 | -1.4444E-03 | 3.0968E-02 |
| 6 | 19.617 | 2.3507E-02 | -4.8752E-02 | -2.0138E-02 | 4.9782E-02 | 8.7619E-03 | -6.7853E-02 | 6.1009E-02 |
| 7 | 23.766 | 1.3491E-02 | -2.8882E-02 | 8.247E-03 | 1.5004E-02 | 4.226E-03 | 1.0177E-03 | 3.3452E-03 |
| 8 | 0 | -8.6507E-02 | 1.4384E-02 | 1.199E-03 | -1.4989E-04 | 3.2687E-03 | 1.6135E-03 | -1.0527E-03 |
| 9 | 0 | -7.2602E-02 | -1.6662E-02 | 2.2984E-03 | 1.218E-03 | -1.302E-03 | -6.7333E-04 | 9.5399E-04 |
| 10 | 4.7146 | -2.4232E-02 | -2.5013E-02 | 1.0532E-02 | -6.8189E-03 | -1.0264E-03 | 6.0671E-04 | 2.6263E-04 |
| 11 | -4.099 | -6.1458E-02 | 2.616E-02 | -1.8396E-03 | 8.1068E-04 | -2.9452E-04 | -5.7128E-05 | 1.5833E-05 |
| 12 | 0 | -1.458E-02 | 8.5162E-03 | 4.8507E-05 | -9.3934E-05 | -4.7417E-06 | 5.4131E-07 | 8.0377E-08 |
| 13 | -22.076 | -4.2257E-02 | 8.9152E-03 | -1.6895E-03 | 1.1587E-04 | 3.1438E-06 | -5.8328E-09 | -5.4126E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.3429 | mm | 0.0174 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 1.8 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, none, 3, 4,
  5, 6, 7, 8, 9, 10, 11, 12, 13, 14.
