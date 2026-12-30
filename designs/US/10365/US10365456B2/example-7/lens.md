# Phone lens, 7 elements

- lens: US10365456B2/example-7
- source: US10365456B2
- example: Example 7, in text.md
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
| 2 | 2.158 | 0.415 | 1.544 / 56.1 | asphere |
| 3 | -135.165 | 0.1 | air | asphere |
| 4 | -252.549 | 0.22 | 1.635 / 24.0 | asphere |
| 5 | 6.167 | 0.372 | air | asphere |
| 6 | 5.119 | 0.298 | 1.544 / 56.1 | asphere |
| 7 | 4.903 | 0.165 | air | asphere |
| 8 | 7.23 | 0.313 | 1.635 / 24.0 | asphere |
| 9 | 7.191 | 0.238 | air | asphere |
| 10 | -4.289 | 0.634 | 1.544 / 56.1 | asphere |
| 11 | -1.256 | 0.1 | air | asphere |
| 12 | -1.725 | 0.221 | 1.635 / 24.0 | asphere |
| 13 | -2.419 | 0.221 | air | asphere |
| 14 | 2.586 | 0.744 | 1.544 / 56.1 | asphere |
| 15 | 1.189 | 0.527 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 | plane plate |
| 17 | infinity | 0.515 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.9E-02 | 1.5E-02 | -7.9E-02 | 8.9E-02 | -5E-02 | -2.3E-02 |
| 3 | 0 | -1.29E-01 | 2.24E-01 | -2.95E-01 | 2.33E-01 | -2.06E-01 | 7.3E-02 |
| 4 | 0 | -2.26E-01 | 5.11E-01 | -6.28E-01 | 4.15E-01 | -2.04E-01 | 6.2E-02 |
| 5 | -75 | -1.38E-01 | 3.03E-01 | -3.77E-01 | 1.99E-01 | -4.6E-02 | 0 |
| 6 | 0 | -1.3E-01 | 2.4E-02 | -3.7E-02 | 3E-03 | -2.3E-02 | 9E-03 |
| 7 | 0 | -1.18E-01 | 7E-03 | -8E-03 | -3.1E-02 | 1.6E-02 | -8E-03 |
| 8 | -50 | -1.5E-01 | 1.7E-02 | -2.4E-02 | 5E-03 | -1E-03 | -3E-03 |
| 9 | 25 | -1.19E-01 | 2E-03 | -8E-03 | 0 | 2E-03 | 0 |
| 10 | 7.25 | 4E-02 | -3.2E-02 | -1E-03 | 1E-03 | 2E-03 | 0 |
| 11 | -0.377 | 5.5E-02 | 1.4E-02 | -3E-03 | -1E-03 | 3E-03 | 0 |
| 12 | 0 | 4.9E-02 | -5E-03 | 1.7E-02 | -9E-03 | 2E-03 | 0 |
| 13 | 0 | 1.7E-02 | 7E-03 | 0 | 1E-03 | 0 | 0 |
| 14 | -15.411 | -7.4E-02 | 5E-03 | 4E-03 | -1E-03 | 0 | 0 |
| 15 | -4.222 | -5E-02 | 1.2E-02 | -2E-03 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.515 | mm | 0.08 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The same example is printed in the sister patents US10018805B2 and US10241300B2, and the three
  texts differ in single digits and signs. The trace decides: a sharp image needs A10 of surface 2
  0.089 (this patent: 0.009); A4 of surface 3 -0.129 (this patent: -0.229); A12 of surface 4 -0.204
  (this patent: -0.203); A10 of surface 5 0.199 (this patent: 0.198); A6 of surface 6 0.024 (this
  patent: -0.024); A12 of surface 6 -0.023 (this patent: -0.025); A6 of surface 11 0.014 (this
  patent: 0.034); A8 of surface 11 -0.003 (this patent: 0.003).
- All terms are printed with three decimals only, so the picture at the edge is less sharp than in
  the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
