# Miniature camera lens, 7 elements, 1.342 mm

- lens: US12130498B2/table-7
- source: US12130498B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.342
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD from the patent "Optical lens
assembly". It has 7 elements and 9 aspheric surfaces. The focal length is 1.342 mm.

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
- Field: not given.
- Image: surface 19, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.8000 | 1 | 1.77 / 49.6 | element 1 |
| 2 | 4.0000 | 2.8 | air |  |
| 3 | 57.0000 | 0.86 | 1.51 / 57.0 | element 2, asphere |
| 4 | 1.5000 | 1.9 | air | asphere |
| 5 | 11.6000 | 1.89 | 1.92 / 20.9 | element 3 |
| 6 | -6.8000 | 0.1 | air |  |
| 7 | -20.0000 | 0.7 | 1.51 / 57.0 | element 4, asphere |
| 8 | 11.1000 | 0.05 | air | asphere |
| 9 | infinity | 0.1 | air | stop |
| 10 | 3.6000 | 2.2 | 1.54 / 56.1 | element 5, asphere |
| 11 | -1.3000 | 0.55 | 1.64 / 23.5 | element 6, asphere |
| 12 | -14.9000 | 0.3 | air | asphere |
| 13 | 4.1500 | 1.7 | 1.54 / 56.1 | element 7, asphere |
| 14 | -3.7000 | 1.05 | air | asphere |
| 15 | infinity | 0.55 | 1.52 / 64.2 | filter or cover glass |
| 16 | infinity | 0.1 | air |  |
| 17 | infinity | 0.4 | 1.52 / 64.2 | filter or cover glass |
| 18 | infinity | 0.884776 | air |  |
| 19 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 145.202 | 9.084E-05 | -2.4868E-04 | 1.888E-05 | -6.7321E-07 | 9.5429E-09 |
| 4 | -1.8818 | 1.4985E-02 | 4.0308E-04 | 1.4002E-04 | -1.9198E-04 | 1.0132E-05 |
| 7 | 94.8612 | -3.0058E-03 | 5.182E-04 | -1.9007E-03 | -8.1632E-05 | 1.4521E-04 |
| 8 | -100.5624 | 3.5544E-03 | -3.4255E-03 | -6.8864E-03 | 1E-05 | 3.7287E-03 |
| 10 | 1.5698 | 2.3997E-03 | -6.7708E-03 | 1.1009E-02 | -1.4434E-01 | 1.1024E-02 |
| 11 | -1.823 | -6.63E-02 | -2.236E-02 | -3.9044E-02 | 2.4753E-02 | -1.1965E-03 |
| 12 | 7.1979 | -7.7873E-03 | 3.2569E-04 | 6.9049E-04 | 4.1945E-05 | -3.2958E-05 |
| 13 | -11.9002 | 7.9914E-04 | 1.8867E-03 | 7.0692E-05 | -1.6079E-05 | 4.3805E-06 |
| 14 | -0.4209 | 8.4326E-03 | 1.2698E-03 | 6.1964E-04 | -1.248E-04 | 1.8948E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.342 | mm | 0.0239 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.95 for the last distance. There the rays do not meet: they come together 0.8848
  behind the last surface, and that distance is used here. The printed one may belong to another
  focus setting or be a misprint.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 56.1,
  1.639 for 1.64 / 23.5, 1.923 for 1.92 / 20.9 the focal length is 1.342 mm and the rays meet; with
  the printed ones it is 1.32 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
