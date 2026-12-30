# Miniature camera lens, 7 elements, 1.357 mm

- lens: US12130498B2/table-1
- source: US12130498B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.357
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD from the patent "Optical lens
assembly". It has 7 elements and 9 aspheric surfaces. The focal length is 1.357 mm.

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
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.0000 | 1.1275 | 1.77 / 49.6 | element 1 |
| 2 | 4.0000 | 2.8003 | air |  |
| 3 | 54.4000 | 0.83 | 1.51 / 57.0 | element 2, asphere |
| 4 | 1.4600 | 1.9 | air | asphere |
| 5 | 11.6000 | 1.89 | 1.92 / 20.9 | element 3 |
| 6 | -6.7000 | 0.1 | air |  |
| 7 | -18.9000 | 0.7 | 1.51 / 57.0 | element 4, asphere |
| 8 | 11.5000 | 0.05 | air | asphere |
| 9 | infinity | 0.1 | air | stop |
| 10 | 3.6000 | 2.2 | 1.53 / 56.1 | element 5, asphere |
| 11 | -1.3000 | 0.55 | 1.64 / 23.5 | element 6, asphere |
| 12 | -16.0000 | 0.26 | air | asphere |
| 13 | 4.0000 | 1.8 | 1.53 / 56.1 | element 7, asphere |
| 14 | -3.8000 | 1.05 | air | asphere |
| 15 | infinity | 0.55 | 1.52 / 64.2 | filter or cover glass |
| 16 | infinity | 0.2 | air |  |
| 17 | infinity | 0.4 | 1.52 / 64.2 | filter or cover glass |
| 18 | infinity | 0.82 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 143.796 | 6.5174E-05 | -2.4829E-04 | 1.9021E-05 | -6.6327E-07 | 3.6893E-09 |
| 4 | -1.8729 | 1.5796E-02 | 3.4639E-04 | 1.5553E-04 | -1.9169E-04 | 3.5898E-06 |
| 7 | 98.7944 | -3.7576E-03 | -2.2886E-04 | -1.4361E-03 | -9.6578E-05 | 3.7072E-05 |
| 8 | -96.8771 | 3.1759E-03 | -4.3976E-03 | -6.3088E-03 | -2.5447E-03 | 5.9209E-03 |
| 10 | 1.8406 | 3.8452E-03 | -6.7443E-03 | 1.0638E-02 | -1.4587E-02 | 1.1203E-02 |
| 11 | -1.839 | -6.4262E-02 | -2.6107E-02 | -4.0523E-02 | 2.5154E-02 | -2.847E-03 |
| 12 | 0.3272 | -7.5228E-03 | 3.7562E-04 | 6.8737E-04 | 9.2191E-05 | -4.5149E-05 |
| 13 | -11.9189 | 3.8191E-04 | 1.8366E-03 | 7.2802E-05 | -1.4974E-05 | 2.494E-06 |
| 14 | -0.3449 | 7.9904E-03 | 1.22E-03 | 6.2564E-04 | -1.2549E-04 | 3.5042E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.357 | mm | 0.012 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.531 for 1.53 / 56.1,
  1.639 for 1.64 / 23.5, 1.923 for 1.92 / 20.9 the focal length is 1.361 mm and the rays meet; with
  the printed ones it is 1.368 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
