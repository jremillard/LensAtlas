# Miniature camera lens, 5 elements, 1.8922 mm

- lens: US11009681B2/table-3
- source: US11009681B2
- example: Table 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8922
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Sintai Optical (Shenzhen) Co., Ltd. from the patent "Photographing lens".
It has 5 elements and 5 aspheric surfaces. The focal length is 1.8922 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 1.7.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.605 | 1.45 | 1.70 / 54 | element 1 |
| 2 | 2.615 | 1.604 | air |  |
| 3 | -125.547 | 3.284 | 1.68 / 22 | element 2, asphere |
| 4 | 73.522 | 1.708 | air | asphere |
| 5 | 4.773 | 3.282 | 1.59 / 66 | element 3 |
| 6 | -4.773 | 0.162 | air |  |
| 7 | infinity | -0.074 | air |  |
| 8 | 3.451 | 1.665 | 1.57 / 55 | element 4, asphere |
| 9 | -2.438 | 0.083 | air |  |
| 10 | -5.183 | 0.473 | 1.62 / 25 | element 5, asphere |
| 11 | 2.309 | 1.073 | air | asphere |
| 12 | infinity | 0.21 | 1.52 / 54.5 | filter or cover glass |
| 13 | infinity | 0.53 | air |  |
| 14 | infinity | 0.4 | 1.5 / 64.2 | filter or cover glass |
| 15 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -2.756E-03 | -3.535E-04 | -1.616E-05 | 1.198E-05 | -1.608E-06 |
| 4 | -200.003 | 8.959E-04 | -6.752E-04 | 4.503E-04 | -9.97E-05 | 1.074E-06 |
| 8 | -0.807 | -1.867E-03 | -3.8E-02 | 5.5E-02 | -4.5E-02 | 1.3E-02 |
| 10 | 3.359 | -4.3E-02 | 4.6E-02 | -1.4E-02 | 4.684E-04 | 9.531E-04 |
| 11 | -0.285 | -4.4E-02 | 6E-02 | -5.6E-02 | 4.1E-02 | -1.3E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8922 | mm | 0.00757 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.523 for 1.52 / 54.5 the focal length is
  1.896 mm and the rays meet; with the printed ones it is 1.896 mm. These finer indices are those of
  common plastics and glasses with the same Abbe number, our choice.
