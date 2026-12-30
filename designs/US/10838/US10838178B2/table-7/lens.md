# Miniature camera lens, 6 elements, 1.046 mm

- lens: US10838178B2/table-7
- source: US10838178B2
- example: Table 4-1, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.046
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Sony Corporation from the patent "Imaging lens". It has 6 elements and 10
aspheric surfaces. The focal length is 1.046 mm.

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
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.296 | 1.3 | 1.589 / 61.3 | element 1 |
| 2 | 3.500 | 1.852 | air |  |
| 3 | 50.211 | 0.56 | 1.544 / 55.5 | element 2, asphere |
| 4 | 1.425 | 1.219 | air | asphere |
| 5 | -3.306 | 1.6 | 1.64 / 23.5 | element 3, asphere |
| 6 | -1.856 | 0.301 | air | asphere |
| 7 | infinity | 0.1 | air | stop |
| 8 | 3.277 | 1.235 | 1.544 / 55.5 | element 4, asphere |
| 9 | -1.364 | 0.045 | air | asphere |
| 10 | -2.021 | 0.48 | 1.64 / 23.5 | element 5, asphere |
| 11 | 1.483 | 0.04 | air | asphere |
| 12 | 1.994 | 1.455 | 1.544 / 55.5 | element 6, asphere |
| 13 | -1.702 | 0.745 | air | asphere |
| 14 | infinity | 1 | 1.5168 / 64.2 | filter or cover glass |
| 15 | infinity | 0.504 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | -1 | 3.4492E-03 | -4.9967E-04 | 5.9441E-05 |
| 4 | -1.15016 | -2.4309E-02 | 2.1443E-02 | -1.3395E-02 |
| 5 | -1 | -4.3367E-02 | -2.3174E-02 | 1.1021E-02 |
| 6 | -1 | 2.1075E-02 | 1.8801E-04 | 2.4021E-03 |
| 8 | -1 | 2.2758E-02 | 3.5892E-02 | -5.7876E-02 |
| 9 | -1 | 6.5E-02 | -8.375E-02 | 2.9893E-02 |
| 10 | -1 | -1.1017E-01 | -9.5259E-02 | 5.8441E-02 |
| 11 | -1 | -1.6209E-01 | 2.4568E-02 | -1.6469E-02 |
| 12 | -1 | -2.9273E-02 | -1.7963E-02 | 6.0867E-03 |
| 13 | -1 | 5.042E-02 | -1.285E-02 | 2.0452E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.046 | mm | 0.00418 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
