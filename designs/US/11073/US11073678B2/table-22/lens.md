# Miniature camera lens, 4 elements, 1.96 mm

- lens: US11073678B2/table-22
- source: US11073678B2
- example: Table 22, TABLE-US-00022 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.96
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 4 elements and 8 aspheric surfaces. The focal length is 1.96 mm, with a half field of 50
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
- Half field: 50 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.8380 | 0.5179 | 1.65 / 23.5 | element 1, asphere |
| 2 | -3.2641 | 0.7462 | air | asphere |
| 3 | infinity | 0.2208 | air | stop |
| 4 | -33.6367 | 0.7763 | 1.55 / 56.1 | element 2, asphere |
| 5 | -7.4822 | 0.2016 | air | asphere |
| 6 | 2.9290 | 0.8642 | 1.55 / 56.1 | element 3, asphere |
| 7 | -1.2434 | 0.05 | air | asphere |
| 8 | 0.9968 | 0.35 | 1.67 / 20.4 | element 4, asphere |
| 9 | 0.5499 | 0.413 | air | asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 11 | infinity | 0.55 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -18.929 | 6.1807E-02 | -1.9653E-02 | 3.6433E-03 | -2.8286E-04 | 2.2128E-06 | 0 |
| 2 | -12.0008 | 1.0665E-01 | -6.3678E-02 | 2.2928E-02 | -4.5698E-03 | 4.4866E-04 | -1.6718E-05 |
| 4 | 20.3667 | -2.5094E-01 | 9.3575E-01 | -6.1312E+00 | 1.9527E+01 | -3.2107E+01 | 2.1523E+01 |
| 5 | 7.9284 | -2.544E-01 | 1.3784E-01 | -1.1005E+00 | 2.165E+00 | -1.9472E+00 | 6.5683E-01 |
| 6 | -2.211 | 1.2755E-01 | -1.4281E-01 | -2.2632E-02 | 5.5795E-02 | -1.8187E-02 | 1.8761E-03 |
| 7 | -4.0445 | 2.0651E-01 | 1.8327E-01 | -5.1541E-01 | 3.6546E-01 | -1.1068E-01 | 1.2465E-02 |
| 8 | -6.2138 | -9.3809E-03 | -2.0258E-01 | 3.5539E-02 | 4.4755E-02 | -1.7298E-02 | 1.5072E-03 |
| 9 | -2.9989 | -1.3484E-01 | -3.4918E-02 | 5.476E-02 | -2.2877E-02 | 4.4359E-03 | -3.3669E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.96 | mm | 0.0249 | printed | TABLE-US-00022 or the text next to it |
| ih | image height of the chief ray, magnitude | 50 deg | 2.26 | mm | 0.0452 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The terms of surface 1 are printed one column too far to the right (r^4 is 0.0000E+00). They are
  moved back here. Only so do the rays of the whole field meet and does the printed image height
  follow, and the other examples have it so.
- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.646 for 1.65 / 23.5, 1.667 for 1.67 / 20.4 the focal length is 1.961 mm and the rays meet; with
  the printed ones it is 1.941 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, none, 3, 4,
  5, 6, 7, 8, 9, 10.
