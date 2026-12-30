# Phone lens, 7 elements

- lens: US10365456B2/example-1
- source: US10365456B2
- example: Example 1, in text.md
- type: phone camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A phone lens by Samsung Electro-Mechanics from the patent "Lens module". It has 7 elements with 14
aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | 1.8598 | 0.518 | 1.544 / 56.1 | asphere |
| 3 | 9.0224 | 0.105 | air | asphere |
| 4 | 3.9767 | 0.22 | 1.635 / 24.0 | asphere |
| 5 | 2.3118 | 0.327 | air | asphere |
| 6 | 6.3324 | 0.47 | 1.544 / 56.1 | asphere |
| 7 | -4.4884 | 0.341 | air | asphere |
| 8 | -1.2726 | 0.22 | 1.635 / 24.0 | asphere |
| 9 | -1.9772 | 0.162 | air | asphere |
| 10 | -1.5843 | 0.22 | 1.544 / 56.1 | asphere |
| 11 | -1.7015 | 0.1 | air | asphere |
| 12 | 2.6609 | 0.519 | 1.635 / 24.0 | asphere |
| 13 | 2.9085 | 0.371 | air | asphere |
| 14 | 2.34792 | 0.641 | 1.544 / 56.1 | asphere |
| 15 | 1.64465 | 0.438 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 | plane plate |
| 17 | infinity | 0.503 | air |  |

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
| 11 | -0.432 | 3.8E-02 | 1.6E-02 | 5E-03 | -4E-03 | 1E-03 | 0 |
| 12 | 0 | -8.8E-02 | -1E-02 | 1.5E-02 | -9E-03 | 2E-03 | 0 |
| 13 | 0 | -9.8E-02 | 1.6E-02 | -4E-03 | 0 | 0 | 0 |
| 14 | -14.574 | -1.44E-01 | 2.3E-02 | 7E-03 | -3E-03 | 0 | 0 |
| 15 | -7.68 | -8.6E-02 | 2.2E-02 | -3E-03 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.503 | mm | 0.091 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The same example is printed in the sister patents US10018805B2 and US10241300B2, and the three
  texts differ in single digits and signs. The trace decides: a sharp image needs A8 of surface 2
  -0.065 (this patent: -5.065); A4 of surface 8 -0.026 (this patent: -0.028); A4 of surface 12
  -0.088 (this patent: -0.068); A12 of surface 13 0 (this patent: 5); A4 of surface 15 -0.086 (this
  patent: -0.088).
- All terms are printed with three decimals only, so the picture at the edge is less sharp than in
  the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
