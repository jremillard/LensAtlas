# Phone lens, 7 elements

- lens: US10365456B2/example-2
- source: US10365456B2
- example: Example 2, in text.md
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
| 2 | 1.823 | 0.592 | 1.544 / 56.1 | asphere |
| 3 | 15.421 | 0.1 | air | asphere |
| 4 | 4.172 | 0.22 | 1.635 / 24.0 | asphere |
| 5 | 2.244 | 0.375 | air | asphere |
| 6 | 7.162 | 0.467 | 1.544 / 56.1 | asphere |
| 7 | -5.106 | 0.336 | air | asphere |
| 8 | -1.312 | 0.24 | 1.635 / 24.0 | asphere |
| 9 | -1.872 | 0.158 | air | asphere |
| 10 | -1.566 | 0.242 | 1.544 / 56.1 | asphere |
| 11 | -1.607 | 0.1 | air | asphere |
| 12 | 2.899 | 0.497 | 1.635 / 24.0 | asphere |
| 13 | 2.731 | 0.29 | air | asphere |
| 14 | 3.143 | 0.724 | 1.544 / 56.1 | asphere |
| 15 | 1.967 | 0.265 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 | plane plate |
| 17 | infinity | 0.501 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -1E-02 | 7E-03 | -6.2E-02 | 7.9E-02 | -6.6E-02 | 1.4E-02 |
| 3 | 0 | -1.27E-01 | 2.4E-01 | -3.7E-01 | 2.82E-01 | -1.16E-01 | 1.7E-02 |
| 4 | 0 | -2.56E-01 | 5.25E-01 | -6.4E-01 | 4.77E-01 | -1.7E-01 | 2.1E-02 |
| 5 | -7.071 | -1.24E-01 | 3.29E-01 | -3.47E-01 | 2.21E-01 | -4.3E-02 | 0 |
| 6 | 0 | -9.9E-02 | 7E-03 | -2.4E-02 | 2.1E-02 | -2E-02 | 2.1E-02 |
| 7 | 0 | -8.1E-02 | -1.1E-02 | 1.3E-02 | -1.9E-02 | 2.4E-02 | -9E-03 |
| 8 | -1.313 | -3.1E-02 | 2.5E-02 | -1.8E-02 | 1.1E-02 | -3E-03 | -1E-03 |
| 9 | -0.514 | -3E-02 | 2.7E-02 | -1E-02 | -2E-03 | 3E-03 | 1E-03 |
| 10 | 0.046 | 4.9E-02 | 8E-03 | 0 | 2E-03 | 2E-03 | 0 |
| 11 | -0.462 | 3.9E-02 | 1.5E-02 | 2E-03 | -4E-03 | 1E-03 | 0 |
| 12 | 0 | -7.6E-02 | -1.2E-02 | 1.4E-02 | -1E-02 | 2E-03 | 0 |
| 13 | 0 | -1.01E-01 | 1.5E-02 | -4E-03 | 0 | 0 | 0 |
| 14 | -22.646 | -1.35E-01 | 2.4E-02 | 7E-03 | -3E-03 | 0 | 0 |
| 15 | -8.489 | -8.1E-02 | 2.3E-02 | -4E-03 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.501 | mm | 0.089 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The same example is printed in the sister patents US10018805B2 and US10241300B2, and the three
  texts differ in single digits and signs. The trace decides: a sharp image needs A4 of surface 9
  -0.03 (this patent: -0.05); A10 of surface 9 -0.002 (this patent: 0.002); A12 of surface 9 0.003
  (this patent: 0.008).
- All terms are printed with three decimals only, so the picture at the edge is less sharp than in
  the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
