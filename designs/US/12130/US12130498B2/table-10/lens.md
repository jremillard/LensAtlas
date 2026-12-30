# Wide-angle lens, 7 elements, 1.324 mm

- lens: US12130498B2/table-10
- source: US12130498B2
- example: Table 10, TABLE-US-00010 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.324
- half_field_deg: 98
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD from the patent "Optical lens
assembly". It has 7 elements and 9 aspheric surfaces. The focal length is 1.324 mm, with a half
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
| 1 | 12.0000 | 1.07 | 1.80 / 46.6 | element 1 |
| 2 | 4.0000 | 2.75 | air |  |
| 3 | 57.2000 | 0.85 | 1.51 / 56.3 | element 2, asphere |
| 4 | 1.5000 | 1.87 | air | asphere |
| 5 | 11.7000 | 1.89 | 1.92 / 20.9 | element 3 |
| 6 | -6.8000 | 0.1 | air |  |
| 7 | -20.0000 | 0.75 | 1.51 / 56.3 | element 4, asphere |
| 8 | 11.0000 | 0.05 | air | asphere |
| 9 | infinity | 0.1 | air | stop |
| 10 | 3.6000 | 2.2 | 1.54 / 56.0 | element 5, asphere |
| 11 | -1.3000 | 0.55 | 1.64 / 23.5 | element 6, asphere |
| 12 | -15.0000 | 0.29 | air | asphere |
| 13 | 4.0000 | 1.71 | 1.54 / 56.0 | element 7, asphere |
| 14 | -3.8000 | 1.05 | air | asphere |
| 15 | infinity | 0.55 | 1.52 / 64.2 | filter or cover glass |
| 16 | infinity | 0.1 | air |  |
| 17 | infinity | 0.4 | 1.52 / 64.2 | filter or cover glass |
| 18 | infinity | 0.867894 | air |  |
| 19 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 147.0342 | 9.0834E-05 | -2.4856E-04 | 1.8901E-05 | -1.3436E-06 | 9.4112E-09 |
| 4 | -0.8798 | 1.5156E-02 | 3.9523E-04 | 1.3745E-04 | -1.9255E-04 | 1.0019E-05 |
| 7 | 94.4058 | -2.9865E-03 | 4.9999E-04 | -1.8662E-03 | -1.5972E-04 | 1.3146E-04 |
| 8 | -100.21 | 3.4323E-03 | -3.3855E-03 | -7.0055E-03 | -3.1314E-03 | 3.5899E-03 |
| 10 | 2.5592 | 2.4037E-03 | -6.9297E-03 | 1.0767E-02 | -1.4561E-02 | 5.7377E-03 |
| 11 | -0.8293 | -6.5733E-02 | -2.2381E-02 | -3.896E-02 | 1.2466E-02 | -2.1671E-03 |
| 12 | 8.1224 | -7.7785E-03 | 3.2616E-04 | 6.9034E-04 | 8.425E-05 | -3.2559E-05 |
| 13 | -10.9126 | 7.8084E-04 | 1.8841E-03 | 7.0703E-05 | -1.6101E-05 | 4.3761E-06 |
| 14 | 0.5766 | 8.4572E-03 | 1.2717E-03 | 6.2001E-04 | -1.2475E-04 | 1.8944E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.324 | mm | 0.0147 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.95 for the last distance. There the rays do not meet: they come together 0.8463
  behind the last surface, and that distance is used here. The printed one may belong to another
  focus setting or be a misprint.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.644 for 1.64 / 23.5,
  1.923 for 1.92 / 20.9 the focal length is 1.319 mm and the rays meet; with the printed ones it is
  1.31 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
