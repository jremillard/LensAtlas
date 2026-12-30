# Wide-angle lens, 4 elements, 2.1 mm

- lens: US11073678B2/table-4
- source: US11073678B2
- example: Table 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.1
- half_field_deg: 49.32
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system". It
has 4 elements and 8 aspheric surfaces. The focal length is 2.1 mm, with a half field of 49.32
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 49.32 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.1168 | 0.5392 | 1.64 / 23.5 | element 1, asphere |
| 2 | -3.6808 | 0.63 | air | asphere |
| 3 | infinity | 0.1278 | air | stop |
| 4 | -5.9166 | 0.6098 | 1.55 / 56.1 | element 2, asphere |
| 5 | -1.5198 | 0.4547 | air | asphere |
| 6 | -1.2117 | 0.723 | 1.55 / 56.1 | element 3, asphere |
| 7 | -0.6638 | 0.05 | air | asphere |
| 8 | 1.3636 | 0.4249 | 1.67 / 20.4 | element 4, asphere |
| 9 | 0.6216 | 0.4301 | air | asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 11 | infinity | 0.6026 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -23.4691 | 4.5057E-02 | -1.9197E-02 | 5.2167E-03 | -7.6811E-04 | 4.5151E-05 | 0 | 0 |
| 2 | -35.6117 | 2.9072E-02 | -1.8661E-02 | 7.6918E-03 | -1.7195E-03 | 1.6378E-04 | -2.7175E-06 | 0 |
| 4 | 18.9378 | -1.8549E-01 | 1.2514E+00 | -1.0383E+01 | 4.4081E+01 | -9.9693E+01 | 9.4465E+01 | 0 |
| 5 | 0 | 1.2772E-02 | -1.6261E-01 | 8.572E-01 | -2.6898E+00 | 4.9218E+00 | -5.3981E+00 | 2.4876E+00 |
| 6 | 0 | 2.6602E-01 | -3.2667E-01 | 3.1388E-01 | 2.3039E-01 | -4.7667E-01 | 2.7607E-01 | -5.5757E-02 |
| 7 | -2.44 | -5.7041E-02 | -4.5869E-01 | 9.9413E-01 | -1.1344E+00 | 6.9413E-01 | -1.6139E-01 | 0 |
| 8 | -1.4876 | -3.1758E-01 | 1.0736E-01 | 6.433E-03 | -3.1927E-02 | 1.375E-02 | -1.8118E-03 | 0 |
| 9 | -4.092 | -1.3644E-01 | 5.3006E-02 | -1.5589E-02 | 2.2763E-03 | -1.3653E-04 | 2.7792E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.1 | mm | 0.0192 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 49.32 deg | 2.4 | mm | 0.048 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, none, 3, 4,
  5, 6, 7, 8, 9, 10.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.642 for 1.64 / 23.5, 1.666 for 1.67 / 20.4 the focal length is 2.103 mm and the rays meet; with
  the printed ones it is 2.083 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
