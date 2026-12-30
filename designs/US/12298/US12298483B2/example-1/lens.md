# Miniature camera lens, 7 elements, 4.543 mm

- lens: US12298483B2/example-1
- source: US12298483B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.543
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Lens module". It has
7 elements and 14 aspheric surfaces. The focal length is 4.543 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.05 in front of surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8598 | 0.518 | 1.544 / 56.1 | element 1 |
| 2 | 9.0224 | 0.105 | air | asphere |
| 3 | 3.9767 | 0.22 | 1.635 / 24.0 | element 2, asphere |
| 4 | 2.3118 | 0.327 | air | asphere |
| 5 | 6.3324 | 0.47 | 1.544 / 56.1 | element 3, asphere |
| 6 | -4.4884 | 0.341 | air | asphere |
| 7 | -1.2726 | 0.22 | 1.635 / 24.0 | element 4, asphere |
| 8 | -1.9772 | 0.162 | air | asphere |
| 9 | -1.5843 | 0.22 | 1.544 / 56.1 | element 5, asphere |
| 10 | -1.7015 | 0.1 | air | asphere |
| 11 | 2.6609 | 0.519 | 1.635 / 24.0 | element 6, asphere |
| 12 | 2.9085 | 0.371 | air | asphere |
| 13 | 2.34792 | 0.641 | 1.544 / 56.1 | element 7, asphere |
| 14 | 1.64465 | 0.438 | air | asphere |
| 15 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass, asphere |
| 16 | infinity | 0.503 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.5E-02 | 3E-03 | -6.5E-02 | 7.3E-02 | -6.7E-02 | 1.3E-02 |
| 3 | 0 | -1.4E-01 | 2.38E-01 | -3.81E-01 | 2.89E-01 | -1.16E-01 | 1.5E-02 |
| 4 | 0 | -2.56E-01 | 5.28E-01 | -6.39E-01 | 4.77E-01 | -1.68E-01 | 1.9E-02 |
| 5 | -8.131 | -1.2E-01 | 3.32E-01 | -3.47E-01 | 2.22E-01 | -4.7E-02 | 0 |
| 6 | 0 | -9E-02 | 1E-02 | -2.2E-02 | 2.2E-02 | -2E-02 | 1.9E-02 |
| 7 | 0 | -5.5E-02 | -1.2E-02 | 1.4E-02 | -1.8E-02 | 2.4E-02 | -1E-02 |
| 8 | -1.897 | -2.6E-02 | 2.3E-02 | -1.7E-02 | 1.1E-02 | -1E-03 | -2E-03 |
| 9 | -0.498 | -2.6E-02 | 3E-02 | -1.1E-02 | -2E-03 | 3E-03 | 1E-03 |
| 10 | 0.055 | 5.8E-02 | 1.1E-02 | 2E-03 | 2E-03 | 1E-03 | 0 |
| 11 | -0.432 | 3.8E-02 | 1.6E-02 | 3E-03 | -4E-03 | 1E-03 | 0 |
| 12 | 0 | -8.8E-02 | -1E-02 | 1.5E-02 | -9E-03 | 2E-03 | 0 |
| 13 | 0 | -9.8E-02 | 1.6E-02 | -4E-03 | 0 | 0 | 0 |
| 14 | -14.574 | -1.44E-01 | 2.3E-02 | 7E-03 | -3E-03 | 0 | 0 |
| 15 | -7.68 | -8.6E-02 | 2.2E-02 | -3E-03 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.543 | mm | 0.0182 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- No field and no image height are printed.
