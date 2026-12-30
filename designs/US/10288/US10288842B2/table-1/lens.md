# Phone lens, 4 elements

- lens: US10288842B2/table-1
- source: US10288842B2
- example: Table 1, in text.md
- type: phone camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A phone lens by Ability from the patent "Optical lens". It has 4 elements with 8 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.814 | 0.669 | 1.54 / 56.0 | asphere |
| 2 | 8.178 | 0.007 | air | asphere |
| 3 | infinity | 0.113 | air | stop |
| 4 | -4.413 | 0.25 | 1.64 / 24.0 | asphere |
| 5 | -9.863 | 1.416 | air | asphere |
| 6 | -5.984 | 1.106 | 1.54 / 56.0 | asphere |
| 7 | -2.172 | 1.135 | air | asphere |
| 8 | -2.934 | 0.33 | 1.54 / 56.0 | asphere |
| 9 | 5.724 | 0.241 | air | asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.17 | plane plate |
| 11 | infinity | 0.57 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.00577 | -2.54E-03 | 1.05E-02 | -1.08E-02 | -4.52E-03 | 9.33E-03 | -5.48E-03 | 0 |
| 2 | 0 | -5.65E-02 | 2.81E-02 | -2.63E-02 | -1.6E-03 | 2.56E-02 | -1.41E-02 | 0 |
| 4 | 0 | 4.62E-02 | 1.82E-02 | 1.21E-02 | -1.23E-02 | 1.26E-04 | 2.26E-03 | 0 |
| 5 | 0 | 9.88E-02 | 5.56E-02 | -4.3E-02 | 5.48E-02 | -4.61E-02 | 1.63E-02 | 0 |
| 6 | 11.8 | -5.46E-03 | -5.82E-03 | 2.56E-03 | -1.65E-04 | -1.24E-03 | 6.99E-04 | -1.28E-04 |
| 7 | -3.27 | -2.37E-02 | -3.58E-04 | -7.88E-04 | 9.4E-04 | -4.78E-04 | 1.04E-04 | -8.91E-06 |
| 8 | -6.07 | -4.38E-02 | -3.6E-03 | 5.86E-03 | -1.83E-03 | 2.86E-04 | -2.26E-05 | 7.11E-07 |
| 9 | 0.954 | -3.82E-02 | 5.49E-03 | -5.82E-04 | 3.34E-05 | -1.34E-06 | 5.91E-08 | -1.9E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.57 | mm | 0.108 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints 0.50 for the thickness of the second lens and 4.0 and 5.0 for two Abbe numbers: a
  digit is lost each time. With 0.250, 24.0 and 56.0, as in the sister table, the image is as sharp
  as there; with 0.50 it is ten times worse.
- The table was read by an AI from the text of the patent and traced before it was taken.
