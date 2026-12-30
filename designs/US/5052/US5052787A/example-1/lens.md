# Viewfinder, 5 elements, angular magnification 0.487 to 0.896

- lens: US5052787A/example-1
- source: US5052787A
- example: Example 1 in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Asahi Kogaku Kogyo K.K. from the patent "Zoom finder". It has 5 elements, 4 of the
surfaces are aspheric. The angular magnification is 0.487 to 0.896. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | d2 | d4 |
|---|---|---|---|
| 1 | 0.487 | 0.676 | 13.513 |
| 2 | 0.896 | 7.632 | 2.464 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.256 | 5.157 | 1.49186 / 57.4 | element 1, asphere |
| 2 | -42.915 | d2 | air | asphere |
| 3 | -22.352 | 1.4 | 1.49186 / 57.4 | element 2, asphere |
| 4 | 10.308 | d4 | air | asphere |
| 5 | -53.776 | 1 | 1.49186 / 57.4 | element 3, asphere |
| 6 | 33.029 | 9.235 | air |  |
| 7 | infinity | 0.5 | 1.49186 / 57.4 | element 4 |
| 8 | infinity | 0.5 | air |  |
| 9 | 35.034 | 1.518 | 1.49186 / 57.4 | element 5 |
| 10 | -29.432 | 11 | air |  |
| 11 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.1779 | -2.90187E-06 | 1.11976E-08 | 5.17127E-10 | -2.78881E-12 |
| 2 | -112.403 | -3.69808E-05 | 3.69766E-07 | -1.17404E-09 | 7.51071E-13 |
| 3 | -96.5595 | -1.76477E-04 | 3.54923E-06 | -2.39254E-08 | 5.65043E-11 |
| 4 | -0.477 | 3.02017E-04 | -7.44094E-06 | 1.70802E-07 | 5.98925E-10 |
| 5 | 76.1502 | 4.66821E-05 | 6.65103E-06 | -9.15617E-08 | 2.25245E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.487 |  | 0.006 | printed | Example 1 in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.896 |  | 0.0068 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Added after a second look at the text: the aspheric terms that the first reading had lost (surface
  1: K, A4, A6, A8, A10).
- Surfaces 7 and 8 are a plane plate with the frame of the picture on it. The frame is seen by
  reflection at surface 6, which is a half mirror; here the light goes straight through.
- With the printed numbers the light leaves with -0.97, -0.64 dioptres for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
