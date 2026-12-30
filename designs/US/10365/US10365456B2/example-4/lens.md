# Phone lens, 7 elements

- lens: US10365456B2/example-4
- source: US10365456B2
- example: Example 4, in text.md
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
| 2 | 1.946 | 0.426 | 1.544 / 56.1 | asphere |
| 3 | 5.74 | 0.102 | air | asphere |
| 4 | 5.025 | 0.25 | 1.635 / 24.0 | asphere |
| 5 | 4.968 | 0.222 | air | asphere |
| 6 | 16.021 | 0.471 | 1.544 / 56.1 | asphere |
| 7 | -2.512 | 0.188 | air | asphere |
| 8 | -1.396 | 0.57 | 1.635 / 24.0 | asphere |
| 9 | -3.15 | 0.174 | air | asphere |
| 10 | -1.832 | 0.34 | 1.544 / 56.1 | asphere |
| 11 | -1.344 | 0.1 | air | asphere |
| 12 | 3.272 | 0.576 | 1.635 / 24.0 | asphere |
| 13 | 2.617 | 0.59 | air | asphere |
| 14 | -5.948 | 0.501 | 1.544 / 56.1 | asphere |
| 15 | 5.208 | 0.139 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 | plane plate |
| 17 | infinity | 0.489 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.9E-02 | 4E-02 | -9.8E-02 | 7.1E-02 | -5E-03 | -4E-02 |
| 3 | 0 | -1.9E-01 | 2.87E-01 | -4.03E-01 | 2.88E-01 | -1.18E-01 | 4E-03 |
| 4 | 0 | -3.27E-01 | 4.85E-01 | -6.17E-01 | 4.61E-01 | -1.65E-01 | 1.5E-02 |
| 5 | -45 | -2.1E-01 | 2.69E-01 | -3.47E-01 | 2.3E-01 | -5.8E-02 | 0 |
| 6 | 0 | -1.26E-01 | 2E-03 | -7E-02 | 0 | -1.2E-02 | 2.3E-02 |
| 7 | 0 | -6.9E-02 | -3.7E-02 | 4E-03 | -2.2E-02 | 2.2E-02 | -9E-03 |
| 8 | -1.319 | -4.7E-02 | 3.4E-02 | -1.4E-02 | 1E-02 | 1E-03 | -4E-03 |
| 9 | 1.905 | -2.2E-02 | 4.6E-02 | -1E-02 | -2E-03 | 3E-03 | 0 |
| 10 | -0.184 | 7.1E-02 | 1.1E-02 | -1E-03 | 1E-03 | 0 | 0 |
| 11 | -0.759 | 1E-01 | 2E-03 | 6E-03 | -3E-03 | 0 | 0 |
| 12 | 0 | -1.06E-01 | 1.3E-02 | 6E-03 | -4E-03 | 0 | 0 |
| 13 | 0 | -1.37E-01 | 3.3E-02 | -5E-03 | 0 | 0 | 0 |
| 14 | -50 | -7.4E-02 | 1E-03 | 7E-03 | -2E-03 | 0 | 0 |
| 15 | -50 | -4.5E-02 | 1.5E-02 | -3E-03 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.489 | mm | 0.086 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The same example is printed in the sister patents US10018805B2 and US10241300B2, and the three
  texts differ in single digits and signs. The trace decides: a sharp image needs A10 of surface 3
  0.288 (this patent: 0.258); A10 of surface 4 0.461 (this patent: 0.481); A10 of surface 7 -0.022
  (this patent: -0.023); A14 of surface 7 -0.009 (this patent: -0.006); A8 of surface 12 0.006 (this
  patent: 0.008); A6 of surface 13 0.033 (this patent: 0.083); A6 of surface 14 0.001 (this patent:
  0.031).
- All terms are printed with three decimals only, so the picture at the edge is less sharp than in
  the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
