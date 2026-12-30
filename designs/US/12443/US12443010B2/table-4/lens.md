# Wide-angle lens, 7 elements, 1.493 mm

- lens: US12443010B2/table-4
- source: US12443010B2
- example: Table 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.493
- half_field_deg: 98
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD. from the patent "Optical lens assembly
and imaging device including seven lenses of −−−++−+ or −−−+−++ refractive powers". It has 7
elements and 7 aspheric surfaces. The focal length is 1.493 mm, with a half field of 98 degrees.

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
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.0000 | 1 | 1.80 / 46.57 | element 1 |
| 2 | 3.5000 | 2.25 | air |  |
| 3 | 11.7000 | 0.6 | 1.77 / 49.61 | element 2 |
| 4 | 2.3000 | 1.57 | air |  |
| 5 | -5.3000 | 0.84 | 1.54 / 56.11 | element 3, asphere |
| 6 | 9.5000 | 0.4 | air | asphere |
| 7 | 4.0000 | 2.1 | 1.92 / 20.88 | element 4 |
| 8 | 54.7000 | 0.1 | air |  |
| 9 | infinity | 0.15 | air | stop |
| 10 | 3.5000 | 2.1 | 1.54 / 56.11 | element 5, asphere |
| 11 | -1.8000 | 0.58 | 1.64 / 23.53 | element 6, asphere |
| 12 | 10.6000 | 0.5 | air | asphere |
| 13 | 3.3000 | 2.4 | 1.59 / 61.16 | element 7, asphere |
| 14 | -4.5000 | 0.1 | air | asphere |
| 15 | infinity | 0.55 | 1.52 / 64.17 | filter or cover glass |
| 16 | infinity | 0.5 | air |  |
| 17 | infinity | 0.4 | 1.52 / 64.17 | filter or cover glass |
| 18 | infinity | 1.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -5.5352E-03 | 6.2754E-04 | 1.7277E-04 | -6.0125E-06 | -2.8063E-06 |
| 6 | -31.188548 | -1.468E-03 | -1.9551E-03 | 1.7968E-03 | -4.2798E-04 | 8.712E-05 |
| 10 | 0 | -5.1674E-03 | -3.006E-03 | 4.5413E-03 | -1.9708E-03 | 1.554E-04 |
| 11 | 0 | -6.7613E-02 | 2.0916E-02 | -1.1965E-02 | 4.6629E-03 | -4.3022E-04 |
| 12 | 0 | -3.0587E-02 | 1.084E-02 | -2.7738E-03 | 5.0917E-04 | -8.1275E-05 |
| 13 | -7.161578 | -4.5768E-03 | 8.3462E-04 | -3.8943E-04 | 7.8644E-05 | -8.9361E-06 |
| 14 | 0 | 1.7889E-03 | -9.1603E-05 | -3.9052E-05 | 1.7705E-06 | 4.2037E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.493 | mm | 0.0223 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.17, 1.544 for 1.54 /
  56.11, 1.639 for 1.64 / 23.53, 1.923 for 1.92 / 20.88 the focal length is 1.501 mm and the rays
  meet; with the printed ones it is 1.514 mm. These finer indices are those of common plastics and
  glasses with the same Abbe number, our choice.
