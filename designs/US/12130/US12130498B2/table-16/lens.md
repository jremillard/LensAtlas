# Wide-angle lens, 7 elements, 1.339 mm

- lens: US12130498B2/table-16
- source: US12130498B2
- example: Table 16, TABLE-US-00016 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.339
- half_field_deg: 98
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD from the patent "Optical lens
assembly". It has 7 elements and 9 aspheric surfaces. The focal length is 1.339 mm, with a half
field of 98 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 98 degrees.
- Image: surface 19, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.5000 | 0.95 | 1.77 / 49.6 | element 1 |
| 2 | 3.9000 | 2.3 | air |  |
| 3 | 72.8000 | 0.9 | 1.51 / 57.0 | element 2, asphere |
| 4 | 1.5000 | 1.88 | air | asphere |
| 5 | 13.5000 | 1.89 | 1.92 / 20.9 | element 3 |
| 6 | -7.7000 | 0.3 | air |  |
| 7 | 82.0000 | 0.6 | 1.51 / 57.0 | element 4, asphere |
| 8 | -132.5000 | 0.05 | air | asphere |
| 9 | infinity | 0.1 | air | stop |
| 10 | 6.0000 | 2.2 | 1.54 / 56.1 | element 5, asphere |
| 11 | -1.4000 | 0.55 | 1.64 / 23.5 | element 6, asphere |
| 12 | -15.9000 | 0.24 | air | asphere |
| 13 | 4.800 | 1.8 | 1.59 / 61.1 | element 7, asphere |
| 14 | -3.9000 | 1.05 | air | asphere |
| 15 | infinity | 0.55 | 1.52 / 64.2 | filter or cover glass |
| 16 | infinity | 0.5 | air |  |
| 17 | infinity | 0.4 | 1.52 / 64.2 | filter or cover glass |
| 18 | infinity | 0.46956 | air |  |
| 19 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 185.6974 | 1.28E-04 | -2.3702E-04 | 2.0051E-05 | -6.8875E-07 | 1.5995E-08 |
| 4 | -0.8793 | 1.4252E-02 | 5.5575E-04 | 1.6295E-04 | -2.1354E-04 | 1.5885E-05 |
| 7 | 0 | -5.3725E-03 | 1.1076E-03 | 1.2287E-03 | -5.2168E-03 | 5.4533E-03 |
| 8 | 0 | 8.6229E-03 | 8.5836E-04 | -5.6865E-03 | 4.2209E-03 | -1.0456E-02 |
| 10 | 10.1875 | 1.2213E-02 | 1.426E-02 | 1.8007E-03 | -3.8744E-02 | 1.4469E-02 |
| 11 | -0.6267 | -8.672E-02 | -1.4084E-02 | -3.2375E-02 | 2.1821E-02 | -5.9221E-03 |
| 12 | -1.908 | -8.3845E-03 | 4.1484E-04 | 6.33E-04 | 4.4256E-05 | -2.4613E-05 |
| 13 | -11.746 | 1.3124E-03 | 2.0433E-03 | 8.7725E-05 | -1.2542E-05 | -4.7043E-07 |
| 14 | 0.6506 | 8.5545E-03 | 1.107E-03 | 6.0702E-04 | -1.2408E-04 | 5.0147E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.339 | mm | 0.0222 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.55 for the last distance. There the rays do not meet: they come together 0.4511
  behind the last surface, and that distance is used here. The printed one may belong to another
  focus setting or be a misprint.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 56.1,
  1.639 for 1.64 / 23.5 the focal length is 1.347 mm and the rays meet; with the printed ones it is
  1.36 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
