# Telephoto lens, 5 elements, 5.51 mm

- lens: US11385439B2/table-4
- source: US11385439B2
- example: Table 4, TABLE-US-00004 in text.md
- type: telephoto lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.51
- half_field_deg: 23.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Optical imaging lens set". It
has 5 elements and 10 aspheric surfaces. The focal length is 5.51 mm, with a half field of 23.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.525 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 23.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4037 | 0.8465 | 1.55 / 56.1 | element 1, asphere |
| 2 | -11.4872 | 0.2394 | air | asphere |
| 3 | 79.5062 | 0.2034 | 1.67 / 20.4 | element 2, asphere |
| 4 | 2.0592 | 0.3648 | air | asphere |
| 5 | -9.1626 | 0.2074 | 1.55 / 56.1 | element 3, asphere |
| 6 | -8.9733 | 1.1864 | air | asphere |
| 7 | -2.1762 | 0.6953 | 1.67 / 20.4 | element 4, asphere |
| 8 | -1.3589 | 0.0384 | air | asphere |
| 9 | -1.8064 | 0.3106 | 1.54 / 55.7 | element 5, asphere |
| 10 | 10.5883 | 0.2566 | air | asphere |
| 11 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 12 | infinity | 0.3911 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.0458 | -2.67E-03 | -2.386E-02 | 1.1076E-01 | -3.4819E-01 | 6.6215E-01 | -7.8704E-01 | 5.6721E-01 | -2.271E-01 | 3.8721E-02 |
| 2 | -12.7583 | 6.3229E-02 | -4.499E-02 | -4.997E-02 | 3.6829E-01 | -8.9131E-01 | 1.2278E+00 | -9.9995E-01 | 4.4817E-01 | -8.516E-02 |
| 3 | -98 | 6.4997E-02 | -1.4071E-01 | 4.2873E-01 | -7.4664E-01 | 7.572E-01 | -3.0827E-01 | -2.6843E-01 | 4.2874E-01 | -1.7461E-01 |
| 4 | -0.8504 | 5.4345E-02 | 2.6876E-01 | -2.4274E+00 | 1.888E+01 | -7.8736E+01 | 1.9942E+02 | -3.0403E+02 | 2.5646E+02 | -9.1648E+01 |
| 5 | -9.0198 | 2.1866E-01 | -1.4396E-01 | 3.1646E+00 | -1.5231E+01 | 4.424E+01 | -8.0607E+01 | 8.8736E+01 | -5.37E+01 | 1.3695E+01 |
| 6 | -23.1311 | 2.5732E-01 | 1.0961E-01 | 3.8398E-01 | 1.153E-01 | -6.4076E+00 | 2.2432E+01 | -3.7036E+01 | 3.055E+01 | -1.0066E+01 |
| 7 | -1.6542 | -2.34E-03 | 5.1551E-02 | -4.0841E-01 | 8.0696E-01 | -8.8734E-01 | 5.7572E-01 | -2.3465E-01 | 6.1232E-02 | -7.8E-03 |
| 8 | -0.9673 | 2.3154E-01 | -8.6167E-01 | 1.3909E+00 | -1.2196E+00 | 5.3627E-01 | -4.648E-02 | -6.264E-02 | 2.698E-02 | -3.49E-03 |
| 9 | -0.0993 | 5.021E-02 | -1.2227E+00 | 2.9297E+00 | -3.3889E+00 | 2.2841E+00 | -9.3846E-01 | 2.3171E-01 | -3.156E-02 | 1.818E-03 |
| 10 | -97.1008 | -3.4612E-01 | 2.1533E-01 | 9.2393E-02 | -2.4238E-01 | 1.7953E-01 | -7.257E-02 | 1.7159E-02 | -2.24E-03 | 1.25E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.51 | mm | 0.0217 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals, so the focal length that follows from the table
  (5.419 mm) can differ a little from the printed one.
