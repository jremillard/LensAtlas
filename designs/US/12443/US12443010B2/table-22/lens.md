# Wide-angle lens, 7 elements, 2.484 mm

- lens: US12443010B2/table-22
- source: US12443010B2
- example: Table 22, TABLE-US-00022 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.484
- half_field_deg: 98
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD. from the patent "Optical lens assembly
and imaging device including seven lenses of −−−++−+ or −−−+−++ refractive powers". It has 7
elements and 9 aspheric surfaces. The focal length is 2.484 mm, with a half field of 98 degrees.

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
| 1 | 18.5008 | 1.26 | 1.78 / 49.61 | element 1 |
| 2 | 5.8592 | 3.2384 | air |  |
| 3 | -187.07 | 0.7 | 1.51 / 56.98 | element 2, asphere |
| 4 | 3.6970 | 3.1884 | air | asphere |
| 5 | -5.3519 | 2.23 | 1.54 / 56.11 | element 3, asphere |
| 6 | -6.3387 | 0.1517 | air | asphere |
| 7 | 11.0187 | 2.8 | 1.85 / 23.79 | element 4 |
| 8 | -11.0187 | 0.0984 | air |  |
| 9 | infinity | 0.2845 | air | stop |
| 10 | 15.8930 | 2.25 | 1.64 / 23.53 | element 5, asphere |
| 11 | 1.2788 | 3.951 | 1.52 / 56.11 | element 6, asphere |
| 12 | -5.5071 | 0.2729 | air | asphere |
| 13 | 9.3095 | 1.942 | 1.53 / 56.11 | element 7, asphere |
| 14 | 55.2895 | 1.2064 | air | asphere |
| 15 | infinity | 0.55 | 1.52 / 64.21 | filter or cover glass |
| 16 | infinity | 1.353 | air |  |
| 17 | infinity | 0.4 | 1.52 / 64.21 | filter or cover glass |
| 18 | infinity | 0.646239 | air |  |
| 19 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 100 | 1.0398E-03 | -1.9738E-05 | 6.9556E-07 | -2.4897E-08 | 3.3278E-10 |
| 4 | -1.8257 | 5.368E-03 | 1.0405E-04 | 2.341E-05 | -9.5314E-07 | 2.3354E-07 |
| 5 | 2.1739 | -2.6553E-03 | 2.3112E-04 | 5.1904E-06 | -2.0496E-06 | 4.346E-07 |
| 6 | 0.295 | -3.2079E-03 | 2.6614E-04 | -2.9186E-05 | 3.7586E-06 | -1.9287E-07 |
| 10 | -75.42 | -5.6252E-03 | 1.3515E-03 | -4.4718E-04 | 9.0306E-05 | -7.6471E-06 |
| 11 | -1.6087 | -2.6063E-03 | 2.0418E-03 | -4.7481E-04 | 6.5525E-05 | -2.0285E-06 |
| 12 | -11.32 | -6.8123E-03 | 7.5354E-04 | -6.2623E-05 | 3.4191E-06 | -4.4273E-10 |
| 13 | -3.3949 | -8.6463E-04 | 1.8401E-05 | 7.8144E-06 | 3.8484E-07 | -1.3099E-08 |
| 14 | -100 | -1.9093E-03 | 1.0663E-04 | 6.0381E-06 | -1.7304E-07 | 3.2425E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.484 | mm | 0.00994 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.2 for the last distance. There the rays do not meet: they come together 0.6462
  behind the last surface, and that distance is used here. The printed one may belong to another
  focus setting or be a misprint.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.21, 1.535 for 1.53 /
  56.11, 1.544 for 1.54 / 56.11 the focal length is 2.483 mm and the rays meet; with the printed
  ones it is 2.49 mm. These finer indices are those of common plastics and glasses with the same
  Abbe number, our choice.
