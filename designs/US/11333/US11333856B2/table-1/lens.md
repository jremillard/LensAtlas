# Miniature camera lens, 6 elements, 1.2717 mm

- lens: US11333856B2/table-1
- source: US11333856B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.2717
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD. from the patent "Optical lens
assembly and imaging device". It has 6 elements and 9 aspheric surfaces. The focal length is 1.2717
mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given.
- Image: surface 17, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.9422 | 1.0824 | 1.77 / 49.61 | element 1 |
| 2 | 4.3000 | 2.5 | air |  |
| 3 | 11.7094 | 1.0824 | 1.51 / 56.29 | element 2, asphere |
| 4 | 1.6321 | 1.7589 | air | asphere |
| 5 | -17.9436 | 2.8 | 1.80 / 35.00 | element 3, asphere |
| 6 | -3.9704 | 0.5412 | air | asphere |
| 7 | infinity | 0.4059 | air | stop |
| 8 | 6.5460 | 2.2 | 1.51 / 56.00 | element 4, asphere |
| 9 | -0.8515 | 0.6765 | 1.58 / 35.00 | element 5, asphere |
| 10 | -36.5828 | 0.1353 | air | asphere |
| 11 | 4.6922 | 1.4864 | 1.63 / 28.00 | element 6, asphere |
| 12 | -4.5496 | 0.1353 | air | asphere |
| 13 | infinity | 0.5 | 1.52 / 64.21 | filter or cover glass |
| 14 | infinity | 0.0348 | air |  |
| 15 | infinity | 0.4 | 1.52 / 64.21 | filter or cover glass |
| 16 | infinity | 2.165767 | air |  |
| 17 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -100 | 3.2086E-04 | -2.1265E-04 | 1.3713E-05 | -3.0135E-07 | 1.1E-08 |
| 4 | -2.2 | 2.9965E-04 | 4.6121E-04 | 1.327E-04 | -1.3511E-06 | 9.0775E-08 |
| 5 | 60 | -1.838E-04 | 8.174E-05 | -1.2984E-04 | -2.4201E-05 | 6.3479E-06 |
| 6 | -4.5 | 2.0053E-04 | -1.8735E-04 | -2.5864E-04 | 1.8301E-05 | -2.4694E-05 |
| 8 | 11.47 | 1.7823E-02 | 7.5286E-04 | 1.7404E-03 | -3.5933E-03 | 1.2147E-03 |
| 9 | -0.8836 | -4.3637E-02 | 1.4743E-02 | -1.6556E-02 | 9.2488E-03 | -2.104E-03 |
| 10 | 273.1383 | 1.8912E-03 | 2.1199E-03 | 3.9693E-04 | -4.3401E-04 | -1.0428E-04 |
| 11 | -8.3262 | 1.7324E-03 | 1.2799E-04 | -6.6879E-05 | 1.1923E-05 | -9.393E-07 |
| 12 | -3.9115 | 4.7151E-03 | -1.1518E-04 | 2.573E-04 | -3.1727E-05 | 9.1656E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.2717 | mm | 0.011 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals, so the focal length that follows from the table
  (1.282 mm) can differ a little from the printed one.
- The table prints 0.065 for the last distance, and the total length 15.8042 (Table 3) holds it.
  There the rays do not meet: they come together 2.166 behind the last surface, and that distance is
  used here. The focal length and the one of the third lens follow. Embodiments 3 and 4 print 1.5142
  and 2.1366 at this place, so the 0.065 is probably a misprint.
