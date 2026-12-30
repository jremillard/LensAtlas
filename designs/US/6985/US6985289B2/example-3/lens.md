# Zoom viewfinder, angular magnification 0.31 to 0.83

- lens: US6985289B2/example-3
- source: US6985289B2
- example: Example 3 in text.md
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
| 1 | 12.85 | 0.5 |
| 2 | 6.32 | 4.47 |
| 3 | 2.32 | 11.04 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.319 | 0.8 | 1.5826 / 29 | element 1, asphere |
| 2 | 14.098 | d2 | air | asphere |
| 3 | 9.595 | 2 | 1.492 / 57.4 | element 2, asphere |
| 4 | -9.804 | d4 | air | asphere |
| 5 | 32.6 | 14.5 | 1.5247 / 56.2 | element 3 |
| 6 | -9.168 | 2 | air | asphere |
| 7 | infinity | 2 | air |  |
| 8 | infinity | 16 | 1.5247 / 56.2 | element 4 |
| 9 | -25.66 | 7 | air |  |
| 10 | 16.984 | 2 | 1.492 / 57.4 | element 5, asphere |
| 11 | -38.851 | 16 | air | asphere |
| 12 | infinity | 0 | air | stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.97E-04 | -1.4E-04 | 2.41E-05 | -1.27E-06 |
| 2 | 0 | -3.56E-04 | 1.14E-05 | 3.52E-06 | -2.01E-07 |
| 3 | 0 | -5.07E-04 | 4.46E-05 | -1.09E-05 | 6.01E-07 |
| 4 | 0 | 2.1E-04 | 3.05E-05 | -9.18E-06 | 4.97E-07 |
| 6 | 0 | 2.95E-03 | -4.43E-04 | 5.92E-05 | -2.83E-06 |
| 10 | 0 | 1.92E-04 | -1.76E-05 | 1.77E-06 | -4.04E-08 |
| 11 | 0 | 3.53E-04 | -3.21E-05 | 2.87E-06 | -6.83E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f3/fw | focal length of surfaces 5 to 6 divided by the focal length of surfaces 1 to 6 | position 1 | 2.77 |  | 0.02 | printed | Example 3, expression (1) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints two checks: the focal length of the third lens divided by the shortest focal
  length of the objective, 2.77 (the table gives 2.77), and the magnification change of the second
  lens, 2.7 (the table gives 2.70).
- For a far object the light leaves with -1.2, -1.2 and -1.1 dioptres, as from an object about 0.7
  to 0.9 m in front of the eye.
- The angular magnification is calculated from the table; the patent does not print it.
- The table was read by an AI from the text of the patent and traced before it was taken.
