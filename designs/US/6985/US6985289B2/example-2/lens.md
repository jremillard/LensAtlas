# Zoom viewfinder, angular magnification 0.31 to 0.83

- lens: US6985289B2/example-2
- source: US6985289B2
- example: Example 2 in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder from the patent "Variable power finder". Three lens groups form a small image at
surface 7, and the eyepiece shows it to the eye at surface 12. Prisms are listed as plane blocks of
glass, so the light path is unfolded. The magnification changes by a factor of 2.7.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Aperture: not given. No expected value depends on it. Use a pupil of 2 mm at surface 12 for
  drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel.

| position | d2 | d4 |
|---|---|---|
| 1 | 13.16 | 0.5 |
| 2 | 6.26 | 4.74 |
| 3 | 2.09 | 11.64 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -73.532 | 0.8 | 1.492 / 57.4 | element 1, asphere |
| 2 | 8.044 | d2 | air | asphere |
| 3 | 8.911 | 1.85 | 1.492 / 57.4 | element 2, asphere |
| 4 | -12.288 | d4 | air | asphere |
| 5 | 13.7 | 11.5 | 1.5247 / 56.2 | element 3 |
| 6 | -17.541 | 2 | air | asphere |
| 7 | infinity | 2 | air |  |
| 8 | infinity | 16 | 1.5247 / 56.2 | element 4 |
| 9 | -15.18 | 7 | air |  |
| 10 | 18.295 | 2 | 1.492 / 57.4 | element 5, asphere |
| 11 | -69.939 | 16 | air | asphere |
| 12 | infinity | 0 | air | stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.23E-03 | 1.31E-05 | 8.98E-06 | -6.05E-07 |
| 2 | 0 | -2.48E-03 | 2.67E-04 | -3.01E-05 | 1.54E-06 |
| 3 | 0 | -1.1E-03 | 2.46E-04 | -3.25E-05 | 1.37E-06 |
| 4 | 0 | -4.13E-04 | 2.09E-04 | -2.76E-05 | 1.15E-06 |
| 6 | 0 | 4.97E-03 | -1.22E-03 | 1.86E-04 | -1.04E-05 |
| 10 | 0 | 2.02E-04 | -2.28E-05 | 1.92E-06 | -4.65E-08 |
| 11 | 0 | 3.51E-04 | -4.01E-05 | 3.25E-06 | -8.18E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f3/fw | focal length of surfaces 5 to 6 divided by the focal length of surfaces 1 to 6 | position 1 | 3.24 |  | 0.02 | printed | Example 2, expression (1) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints two checks: the focal length of the third lens divided by the shortest focal
  length of the objective, 3.24 (the table gives 3.24), and the magnification change of the second
  lens, 2.7 (the table gives 2.68).
- For a far object the light leaves with -1.5, -1.5 and -1.6 dioptres, as from an object about 0.7
  to 0.9 m in front of the eye.
- The angular magnification is calculated from the table; the patent does not print it.
- The table was read by an AI from the text of the patent and traced before it was taken.
