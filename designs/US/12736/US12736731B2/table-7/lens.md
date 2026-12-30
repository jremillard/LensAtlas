# Miniature camera lens, 6 elements, 1.38 mm

- lens: US12736731B2/table-7
- source: US12736731B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Visual optical system".
It has 6 elements and 12 aspheric surfaces. The focal length is 1.38 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 29.56 from surface 1.
- Stop: 0.0304 in front of surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.9072 | 0.2682 | 1.647 / 19.24 | element 1, asphere |
| 2 | -1.2855 | 0.01 | air | asphere |
| 3 | 1.1010 | 0.2875 | 1.537 / 56.14 | element 2, asphere |
| 4 | 9.7297 | 0.2344 | air | asphere |
| 5 | 1.7455 | 0.2542 | 1.537 / 56.14 | element 3, asphere |
| 6 | -10.6372 | 0.457 | air | asphere |
| 7 | -0.3751 | 0.2054 | 1.647 / 19.24 | element 4, asphere |
| 8 | -0.7200 | 0.0155 | air | asphere |
| 9 | 3.7150 | 0.1263 | 1.647 / 19.24 | element 5, asphere |
| 10 | -0.9098 | 0.01 | air | asphere |
| 11 | 0.9057 | 0.2542 | 1.537 / 56.14 | element 6, asphere |
| 12 | 0.5726 | 0.2 | air | asphere |
| 13 | infinity | 0.21 | 1.510 / 64.17 | filter or cover glass |
| 14 | infinity | 0.2211 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.6922E-01 | -6.5309E-03 | 6.5483E-03 | 7.0913E-07 | 7.5697E-05 | 1.6836E-04 | 5.4661E-05 |
| 2 | 0 | 1.6352E-01 | -8.2064E-03 | 1.0205E-03 | -1.5568E-04 | -9.4174E-05 | 4.6998E-05 | 9.0757E-06 |
| 3 | 0 | -2.3583E-02 | 1.9239E-04 | -6.1602E-04 | 2.1445E-05 | -5.8011E-06 | 2.5308E-05 | -4.442E-06 |
| 4 | 0 | -7.0578E-02 | 7.4692E-03 | -1.1089E-03 | 2.3816E-05 | -2.2994E-05 | 7.2955E-06 | 2.0594E-05 |
| 5 | 0 | -7.7468E-02 | -5.3639E-04 | 9.5329E-05 | -1.275E-04 | 1.1351E-05 | 2.2282E-05 | 6.6044E-07 |
| 6 | 0 | -5.327E-02 | -7.3123E-03 | 3.7737E-04 | -2.4031E-04 | -4.7558E-05 | 1.9073E-05 | -8.8679E-07 |
| 7 | -1 | 1.5556E-01 | -1.6048E-02 | 9.1178E-03 | -2.4387E-03 | -1.7633E-04 | 1.1447E-04 | -9.9645E-05 |
| 8 | -1 | -1.2256E-02 | 3.3919E-02 | 1.4764E-02 | -6.9962E-04 | 5.6132E-04 | 3.5281E-04 | -9.1916E-05 |
| 9 | 0 | -4.9514E-01 | 1.2081E-02 | 7.4383E-03 | -4.0352E-03 | 2.7761E-03 | -5.4058E-04 | -2.1281E-04 |
| 10 | -1 | 3.5411E-01 | -3.518E-02 | 6.2496E-03 | -7.5297E-03 | 4.6737E-03 | -5.4497E-04 | -5.8916E-04 |
| 11 | -1 | -1.7596E+00 | 4.127E-01 | -1.0728E-01 | 3.5434E-02 | -1.9493E-02 | 1.4959E-02 | -5.8271E-03 |
| 12 | -1 | -3.5739E+00 | 6.4909E-01 | -2.0739E-01 | 9.6065E-02 | -2.7695E-02 | 1.3137E-02 | -9.212E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f1 | focal length of element 1 (surfaces 1 to 2) | alone in air | -6.61 | mm | 0.0397 | printed | TABLE-US-00009 |
| f2 | focal length of element 2 (surfaces 3 to 4) | alone in air | 2.29 | mm | 0.0137 | printed | TABLE-US-00009 |
| f3 | focal length of element 3 (surfaces 5 to 6) | alone in air | 2.81 | mm | 0.0169 | printed | TABLE-US-00009 |
| f4 | focal length of element 4 (surfaces 7 to 8) | alone in air | -1.58 | mm | 0.0095 | printed | TABLE-US-00009 |
| f5 | focal length of element 5 (surfaces 9 to 10) | alone in air | 1.14 | mm | 0.0068 | printed | TABLE-US-00009 |
| f6 | focal length of element 6 (surfaces 11 to 12) | alone in air | -3.96 | mm | 0.0238 | printed | TABLE-US-00009 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- This is the camera that looks at the eye through the display optics; only its own six lenses are
  given here. The display optics in front (three lenses with folded light path in the display
  direction) are printed in the same table, but the unit of their aspheric terms is not. The printed
  focal length, 1.68, is that of the whole system, not of this camera. The focal length of the
  camera, 1.38 mm, is calculated.
- The object distance is calculated: the eye is 12.000 in front of the display optics, and these
  make a virtual image of it 29.56 in front of surface 1. The rays then meet within 0.04 of the
  printed image plane.
