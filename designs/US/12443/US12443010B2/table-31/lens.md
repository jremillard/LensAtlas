# Camera lens, 7 elements, 2.2959 mm

- lens: US12443010B2/table-31
- source: US12443010B2
- example: Table 31, TABLE-US-00031 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.2959
- half_field_deg: 105.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD. from the patent "Optical lens assembly and
imaging device including seven lenses of −−−++−+ or −−−+−++ refractive powers". It has 7 elements
and 6 aspheric surfaces. The focal length is 2.2959 mm, with a half field of 105.5 degrees.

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
- Half field: 105.5 degrees.
- Image: surface 17, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.4000 | 1.1 | 1.77 / 49.63 | element 1 |
| 2 | 5.8127 | 3.3023 | air |  |
| 3 | 19.7800 | 0.91 | 1.69 / 54.57 | element 2 |
| 4 | 3.5797 | 3.5856 | air |  |
| 5 | -4.2688 | 2.42 | 1.59 / 61.16 | element 3, asphere |
| 6 | -70.0000 | 0.1791 | air | asphere |
| 7 | 4.1875 | 3.45 | 1.74 / 49.34 | element 4, asphere |
| 8 | -22.5930 | 0.0181 | air | asphere |
| 9 | infinity | 0.3509 | air | stop |
| 10 | 4.3731 | 3.47 | 1.50 / 81.59 | element 5 |
| 11 | -2.8900 | 0.71 | 1.77 / 25.72 | element 6 |
| 12 | 8.7000 | 0.4652 | air |  |
| 13 | 7.5602 | 3.372 | 1.59 / 61.16 | element 7, asphere |
| 14 | -4.7302 | 0.1481 | air | asphere |
| 15 | infinity | 0.55 | 1.52 / 64.21 | filter or cover glass |
| 16 | infinity | 2.596165 | air |  |
| 17 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | -6.3 | -8.2994E-03 | 8.6621E-04 | -9.7719E-05 | 6.9255E-06 | -1.5023E-07 |
| 6 | 180 | -4.4028E-04 | 2.1103E-05 | 7.4236E-06 | -5.2422E-07 | 4.8998E-08 |
| 7 | -0.6592 | 5.864E-05 | 1.2611E-04 | 8.3465E-06 | -9.7213E-07 | 3.697E-10 |
| 8 | -150 | 1.4356E-03 | 4.5836E-04 | -2.0429E-05 | 1.9197E-06 | 9.9586E-07 |
| 13 | -5.22 | -1.9882E-03 | 1.1805E-04 | 3.0623E-05 | -4.3412E-06 | 2.598E-07 |
| 14 | -0.1607 | 1.1039E-03 | -9.538E-05 | 3.5686E-05 | -3.7931E-06 | 1.6879E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.2959 | mm | 0.00918 | printed | TABLE-US-00031 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 2.4812 for the last distance. There the rays do not meet: they come together
  2.5962 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.21 the focal length is
  2.302 mm and the rays meet; with the printed ones it is 2.302 mm. These finer indices are those of
  common plastics and glasses with the same Abbe number, our choice.
