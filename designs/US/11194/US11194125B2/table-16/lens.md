# Miniature camera lens, 3 elements, 4.08 mm

- lens: US11194125B2/table-16
- source: US11194125B2
- example: Table 16, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.08
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Iris lens assembly". It
has 3 elements and 6 aspheric surfaces. The focal length is 4.08 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 260 from surface 1.
- Stop: 0.5406 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 1.45.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.0428 | 0.6833 | 1.53 / 55.8 | element 1, asphere |
| 2 | 3.2176 | 0.842 | air | asphere |
| 3 | -3.9183 | 0.24 | 1.62 / 23.5 | element 2, asphere |
| 4 | 3.5788 | 0.4526 | air | asphere |
| 5 | 5.2361 | 0.4099 | 1.53 / 55.8 | element 3, asphere |
| 6 | 5.5719 | 0.4623 | air | asphere |
| 7 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 8 | infinity | 0.4044 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.1928 | 8.0643E-03 | -1.888E-02 | 1.8767E-01 | -6.0247E-01 | 1.0816E+00 | -9.7394E-01 | 3.6385E-01 | 0 | 0 |
| 2 | 8.0953 | -5.6262E-04 | 1.2301E-02 | -1.3183E-01 | 3.8361E-01 | -6.3266E-01 | 5.0336E-01 | -1.4563E-01 | 0 | 0 |
| 3 | -24.236 | -3.4851E-01 | -6.3813E-01 | 9.7289E+00 | -1.5732E+02 | 1.4515E+03 | -8.2568E+03 | 2.8087E+04 | -5.2495E+04 | 4.1423E+04 |
| 4 | -99 | 2.4799E-01 | -4.1124E-01 | -3.6068E+00 | 5.0798E+01 | -3.2346E+02 | 1.2185E+03 | -2.769E+03 | 3.5081E+03 | -1.9011E+03 |
| 5 | -22.9938 | -6.2116E-02 | 7.8418E-02 | 9.8898E-02 | -2.5247E-01 | 2.824E-01 | -2.7502E-01 | 1.9632E-01 | -6.3552E-02 | 2.7381E-03 |
| 6 | 14.1828 | -1.6758E-01 | 4.659E-02 | -5.5523E-02 | 1.8956E-01 | -3.8771E-01 | 4.7681E-01 | -3.6868E-01 | 1.6241E-01 | -3.0356E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.08 | mm | 0.0485 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals, so the focal length that follows from the table
  (4.039 mm) can differ a little from the printed one.
