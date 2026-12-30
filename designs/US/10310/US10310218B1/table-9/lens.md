# Miniature camera lens, 6 elements, 4.127 mm, f/2.2

- lens: US10310218B1/table-9
- source: US10310218B1
- example: TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.127
- f_number: 2.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.127 mm at f/2.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2 behind surface 1, as printed in the patent.
- F-number 2.2 (focal length divided by entrance pupil diameter).
- Field: image heights up to 3.928.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.874 | 0.554 | 1.5439 / 55.95 | element 1, asphere |
| 2 | 4.820 | 0.102 | air | asphere |
| 3 | 5.096 | 0.287 | 2.1021 / 16.77 | element 2, asphere |
| 4 | 3.666 | 0.352 | air | asphere |
| 5 | -23.404 | 0.601 | 1.7130 / 53.87 | element 3, asphere |
| 6 | -3.734 | 0.362 | air | asphere |
| 7 | -4.717 | 0.159 | 1.6355 / 23.97 | element 4, asphere |
| 8 | -9.235 | 0.3 | air | asphere |
| 9 | 2.998 | 0.564 | 1.5352 / 56.12 | element 5, asphere |
| 10 | -97.020 | 0.905 | air | asphere |
| 11 | -1.399 | 0.199 | 1.5352 / 56.12 | element 6, asphere |
| 12 | -40.668 | 0.35 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 | filter or cover glass |
| 14 | infinity | 0.139 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.23223 | 1.4003E-02 | -2.2875E-02 | 1.2285E-02 | 2.9467E-02 | -9.045E-03 | -9.2448E-03 | 4.2292E-03 |
| 2 | 21.001 | -1.3504E-01 | 1.1575E-01 | -2.3989E-02 | -8.0692E-03 | 4.0114E-02 | 1.6174E-02 | -4.2251E-02 |
| 3 | 21.549 | -1.3451E-01 | 1.506E-01 | -5.3621E-02 | -1.2442E-02 | 1.3205E-02 | 5.0007E-03 | -1.7891E-02 |
| 4 | 5.6285 | -6.265E-02 | 1.075E-01 | -3.1221E-02 | 6.6532E-03 | -3.8785E-02 | 4.1705E-02 | -1.8032E-02 |
| 5 | 0 | -5.5251E-02 | 9.56E-04 | -2.1387E-03 | -1.821E-02 | 2.0992E-02 | -2.5451E-02 | 1.418E-02 |
| 6 | -2.6468 | -6.4266E-02 | -2.0051E-02 | 6.1693E-04 | 2.9376E-03 | -1.252E-02 | 9.4352E-03 | -3.1995E-03 |
| 7 | -66.703 | -1.2301E-01 | 7.1033E-02 | -1.3977E-02 | -1.9892E-04 | 2.4556E-03 | -1.272E-03 | 1.8037E-04 |
| 8 | -2.703 | -1.2244E-01 | 6.099E-02 | -6.6817E-04 | -2.0035E-03 | -2.935E-04 | 1.0694E-04 | -1.2333E-05 |
| 9 | -5.3858 | -6.635E-02 | -4.1417E-04 | -1.7434E-03 | -1.2494E-03 | 5.7214E-04 | -1.9995E-04 | 6.8766E-06 |
| 10 | -1054.4 | 3.4116E-02 | -3.1844E-02 | 9.0268E-03 | -1.5401E-03 | 1.807E-04 | -1.544E-05 | 8.7746E-07 |
| 11 | -1.6372 | 2.192E-02 | -1.5644E-02 | 5.8306E-03 | -9.8863E-04 | 8.9921E-05 | -4.2179E-06 | 7.344E-08 |
| 12 | 176.84 | 5.3036E-03 | -8.2951E-03 | 2.6583E-03 | -5.1078E-04 | 5.2741E-05 | -2.6714E-06 | 5.594E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.127 | mm | 0.0165 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 12, 15, 16.
