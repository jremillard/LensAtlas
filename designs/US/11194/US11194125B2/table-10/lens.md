# Miniature camera lens, 3 elements, 3.94 mm

- lens: US11194125B2/table-10
- source: US11194125B2
- example: Table 10, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.94
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Iris lens assembly". It
has 3 elements and 6 aspheric surfaces. The focal length is 3.94 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 260 from surface 1.
- Stop: 0.4827 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 1.4.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.0586 | 0.6544 | 1.53 / 55.8 | element 1, asphere |
| 2 | 3.9977 | 0.7161 | air | asphere |
| 3 | -2.1496 | 0.3431 | 1.62 / 23.5 | element 2, asphere |
| 4 | -17.3495 | 0.519 | air | asphere |
| 5 | 8.0787 | 0.389 | 1.53 / 55.8 | element 3, asphere |
| 6 | 3.9131 | 0.4684 | air | asphere |
| 7 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 8 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.1971 | 1.2319E-02 | 3.7947E-02 | -1.9381E-01 | 1.0504E+00 | -3.2546E+00 | 6.3644E+00 | -7.5661E+00 | 5.0445E+00 | -1.4481E+00 |
| 2 | 11.1786 | 3.0785E-02 | -2.263E-02 | 1.2698E-01 | -4.5658E-01 | 6.0715E-01 | 3.33E-01 | -2.4165E+00 | 3.132E+00 | -1.4695E+00 |
| 3 | -98.9559 | -9.9775E-01 | 1.1166E+01 | -1.1312E+02 | 8.7393E+02 | -4.9069E+03 | 1.8679E+04 | -4.51E+04 | 6.1734E+04 | -3.6244E+04 |
| 4 | -99 | 5.4455E-01 | -4.7677E-01 | 3.5692E+00 | -3.3203E+01 | 1.6372E+02 | -4.3542E+02 | 5.3015E+02 | 4.6745E+01 | -3.2393E+02 |
| 5 | 19.8781 | 1.5565E-01 | -5.2177E-01 | 2.1161E+00 | -6.7654E+00 | 1.5131E+01 | -2.1955E+01 | 1.9517E+01 | -9.6009E+00 | 1.9932E+00 |
| 6 | -5.3078 | 4.9992E-02 | -5.6897E-01 | 2.0109E+00 | -4.9764E+00 | 8.137E+00 | -8.3543E+00 | 5.0476E+00 | -1.5656E+00 | 1.7394E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.94 | mm | 0.0408 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals, so the focal length that follows from the table
  (3.906 mm) can differ a little from the printed one.
- Two terms are printed without their minus sign: A12 of surface 3 (4.9069E+03) and A14 of surface 4
  (4.3542E+02). As printed the rays do not meet; with these they meet within about 10 micrometers
  inside 85 percent of the aperture.
