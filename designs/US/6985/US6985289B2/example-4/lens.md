# Zoom viewfinder, angular magnification 0.32 to 0.85

- lens: US6985289B2/example-4
- source: US6985289B2
- example: Example 4 in text.md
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
| 1 | 11.84 | 0.5 |
| 2 | 5.6 | 4.33 |
| 3 | 1.74 | 10.69 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.3 | 0.8 | 1.492 / 57.4 | element 1, asphere |
| 2 | 14 | d2 | air | asphere |
| 3 | 9.612 | 2 | 1.492 / 57.4 | element 2, asphere |
| 4 | -9.2 | d4 | air | asphere |
| 5 | 34.58 | 14.5 | 1.5247 / 56.2 | element 3 |
| 6 | -8.673 | 2 | air | asphere |
| 7 | infinity | 2 | air |  |
| 8 | infinity | 16 | 1.5247 / 56.2 | element 4 |
| 9 | -24.1 | 7 | air |  |
| 10 | 18.026 | 2 | 1.492 / 57.4 | element 5, asphere |
| 11 | -37.078 | 16 | air | asphere |
| 12 | infinity | 0 | air | stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 4.38E-04 | -8.35E-05 | 2.31E-05 | -1.55E-06 |
| 2 | 0 | -3.95E-04 | 5.67E-05 | 5.26E-06 | -6.52E-07 |
| 3 | 0 | -5.12E-04 | 7.05E-06 | -8.25E-06 | 5.05E-07 |
| 4 | 0 | 2.21E-04 | 1.35E-05 | -9.33E-06 | 5.12E-07 |
| 6 | 0 | 1.21E-03 | 1.5E-04 | -1.22E-05 | 2.08E-07 |
| 10 | 0 | 2.12E-04 | -2.08E-05 | 1.66E-06 | -3.1E-08 |
| 11 | 0 | 3.67E-04 | -3.57E-05 | 2.74E-06 | -5.64E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f3/fw | focal length of surfaces 5 to 6 divided by the focal length of surfaces 1 to 6 | position 1 | 2.61 |  | 0.02 | printed | Example 4, expression (1) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints two checks: the focal length of the third lens divided by the shortest focal
  length of the objective, 2.61 (the table gives 2.61), and the magnification change of the second
  lens, 2.7 (the table gives 2.68).
- For a far object the light leaves with -1.3, -1.3 and -1.3 dioptres, as from an object about 0.7
  to 0.9 m in front of the eye.
- The angular magnification is calculated from the table; the patent does not print it.
- The table of this example prints no Abbe numbers. They are taken from the other examples, which
  use the same indices.
- The table was read by an AI from the text of the patent and traced before it was taken.
