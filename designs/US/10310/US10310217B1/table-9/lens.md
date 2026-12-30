# Miniature camera lens, 6 elements, 4.434 mm, f/2.2

- lens: US10310217B1/table-9
- source: US10310217B1
- example: Table 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.434
- f_number: 2.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.434 mm at f/2.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.25 behind surface 1, as printed in the patent.
- F-number 2.2 (focal length divided by entrance pupil diameter).
- Field: image heights up to 3.928.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.682 | 0.57 | 1.5439 / 55.95 | element 1, asphere |
| 2 | 15.248 | 0.061 | air | asphere |
| 3 | 8.681 | 0.319 | 1.6448 / 22.44 | element 2, asphere |
| 4 | 3.018 | 0.43 | air | asphere |
| 5 | -23.983 | 0.313 | 1.7410 / 52.64 | element 3, asphere |
| 6 | -6.620 | 0.324 | air | asphere |
| 7 | -5.490 | 0.453 | 1.6355 / 23.97 | element 4, asphere |
| 8 | -15.674 | 0.362 | air | asphere |
| 9 | 2.835 | 0.689 | 1.5352 / 56.12 | element 5, asphere |
| 10 | -12.041 | 0.624 | air | asphere |
| 11 | -1.362 | 0.264 | 1.7410 / 52.64 | element 6, asphere |
| 12 | -5.979 | 0.35 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 | filter or cover glass |
| 14 | infinity | 0.139 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.27423 | 4.294E-03 | 6.6904E-03 | -3.0512E-02 | -2.1677E-04 | 6.924E-03 | 1.8958E-02 | -2.5598E-02 |
| 2 | 132.46 | -1.1657E-01 | 1.2021E-01 | -4.5125E-02 | -5.2342E-02 | 8.4167E-03 | 1.8521E-02 | -1.0367E-02 |
| 3 | 54.124 | -1.39E-01 | 1.952E-01 | -6.5034E-02 | -3.8705E-02 | -1.238E-03 | 1.5688E-02 | 6.9566E-05 |
| 4 | 4.8512 | -5.7375E-02 | 1.0002E-01 | -3.0689E-02 | 6.0254E-03 | -2.7741E-02 | 5.2435E-02 | -2.6946E-02 |
| 5 | 0 | -1.0755E-01 | -1.9056E-02 | -9.653E-03 | -2.16E-02 | 5.0122E-02 | 5.0871E-03 | -6.8572E-03 |
| 6 | -5.2949 | -8.6978E-02 | -3.3074E-02 | 1.0432E-02 | 1.8193E-02 | -1.1399E-02 | 4.6331E-03 | 1.8748E-03 |
| 7 | -103.45 | -1.0933E-01 | 7.6269E-02 | -1.2337E-02 | -1.555E-03 | 1.3785E-03 | -1.4262E-03 | 3.0767E-04 |
| 8 | -192.29 | -1.1158E-01 | 6.0509E-02 | -2.2382E-03 | -2.3317E-03 | -3.1165E-04 | 1.2937E-04 | 3.0003E-06 |
| 9 | -5.0164 | -6.4599E-02 | 4.5523E-03 | 1.0292E-04 | -9.6939E-04 | 5.9272E-04 | -1.8914E-04 | 2.2639E-05 |
| 10 | 0 | 2.3688E-02 | -2.971E-02 | 9.1054E-03 | -1.5564E-03 | 1.7183E-04 | -1.5412E-05 | 7.4571E-07 |
| 11 | -1.8327 | 2.0563E-02 | -1.585E-02 | 5.8112E-03 | -9.9052E-04 | 8.9636E-05 | -4.2268E-06 | 8.3214E-08 |
| 12 | -4.9266 | 7.1025E-03 | -8.0498E-03 | 2.6522E-03 | -5.1374E-04 | 5.2486E-05 | -2.6785E-06 | 5.8466E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.434 | mm | 0.0177 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 12, 15, 16.
