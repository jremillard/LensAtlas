# Phone lens, 7 elements

- lens: US10365456B2/example-6
- source: US10365456B2
- example: Example 6, in text.md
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
| 2 | 2.143 | 0.439 | 1.544 / 56.1 | asphere |
| 3 | -51.915 | 0.111 | air | asphere |
| 4 | -52.701 | 0.224 | 1.635 / 24.0 | asphere |
| 5 | 6.117 | 0.345 | air | asphere |
| 6 | 4.745 | 0.289 | 1.544 / 56.1 | asphere |
| 7 | 4.527 | 0.196 | air | asphere |
| 8 | 6.434 | 0.31 | 1.635 / 24.0 | asphere |
| 9 | 7.057 | 0.252 | air | asphere |
| 10 | -4.163 | 0.578 | 1.544 / 56.1 | asphere |
| 11 | -1.287 | 0.194 | air | asphere |
| 12 | -1.732 | 0.3 | 1.635 / 24.0 | asphere |
| 13 | -2.448 | 0.221 | air | asphere |
| 14 | 2.768 | 0.664 | 1.544 / 56.1 | asphere |
| 15 | 1.208 | 0.489 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 | plane plate |
| 17 | infinity | 0.515 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -2E-02 | 1.7E-02 | -7.8E-02 | 8.5E-02 | -4.3E-02 | -1.9E-02 |
| 3 | 0 | -1.29E-01 | 2.21E-01 | -2.88E-01 | 2.5E-01 | -2.05E-01 | 6.4E-02 |
| 4 | 0 | -2.33E-01 | 5.16E-01 | -6.21E-01 | 4.17E-01 | -2E-01 | 4.9E-02 |
| 5 | -75 | -1.48E-01 | 3.12E-01 | -3.76E-01 | 1.97E-01 | -4.7E-02 | 0 |
| 6 | 0 | -1.23E-01 | 1.7E-02 | -3.1E-02 | 7E-03 | -1.9E-02 | 9E-03 |
| 7 | 0 | -1.05E-01 | -4E-03 | -6E-03 | -2.8E-02 | 1.7E-02 | -7E-03 |
| 8 | -50 | -1.41E-01 | 1.4E-02 | -2.7E-02 | 4E-03 | 0 | -2E-03 |
| 9 | 25 | -1.21E-01 | 0 | -8E-03 | -1E-03 | 2E-03 | 0 |
| 10 | 7.02 | 3.7E-02 | -2.9E-02 | -2E-03 | 2E-03 | 3E-03 | 0 |
| 11 | -0.33 | 5.9E-02 | 1.2E-02 | -1E-03 | 0 | 3E-03 | 0 |
| 12 | 0 | 4.2E-02 | -2E-03 | 1.7E-02 | -9E-03 | 2E-03 | 0 |
| 13 | 0 | 1.6E-02 | 6E-03 | 0 | 1E-03 | 0 | 0 |
| 14 | -24.215 | -7.4E-02 | 4E-03 | 5E-03 | -1E-03 | 0 | 0 |
| 15 | -4.495 | -5.2E-02 | 1.3E-02 | -2E-03 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.515 | mm | 0.083 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The same example is printed in the sister patents US10018805B2 and US10241300B2, and the three
  texts differ in single digits and signs. The trace decides: a sharp image needs radius of surface
  9 7.057 (this patent: -7.057); A6 of surface 5 0.312 (this patent: 0.512); A10 of surface 6 0.007
  (this patent: 0.002); K of surface 11 -0.33 (this patent: -0.35); A10 of surface 12 -0.009 (this
  patent: 0.009); A6 of surface 13 0.006 (this patent: 0.008).
- All terms are printed with three decimals only, so the picture at the edge is less sharp than in
  the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
