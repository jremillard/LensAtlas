# Compact two-group zoom lens with gradient glass, example 5

- lens: US5808811A/example-5
- source: US5808811A
- example: Example 5
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a compact camera with a short back distance. It has only a few lenses, because
gradient glass takes over part of the work. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 5.
- Aperture: see the table.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 |
|---|---|---|---|---|---|
| 1 | 39.01 | 3.6 | 29.01 | 14.38 | 8.59359 |
| 2 | 55.45 | 5.12 | 21.31 | 8.09 | 24.8502 |
| 3 | 78.84 | 7.28 | 15.34 | 3.65 | 48.0405 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.7453 | 2.9747 | 1.58423/30.49 | asphere |
| 2 | 12.9783 | 4.6232 | air | asphere |
| 3 | 41.1615 | 6.6179 | 1.56384/60.70 |  |
| 4 | -15.6523 | 0.6863 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -75.1729 | 3.8706 | gradient 1 |  |
| 7 | -20.405 | 4.608 | air |  |
| 8 | -12.9523 | 3.74 | 1.77250/49.60 |  |
| 9 | -113.306 | d9 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.931E-04 | -7.3835E-07 | 9.3889E-09 | -4.3332E-11 |
| 2 | 0 | -1.8588E-04 | -5.0525E-07 | 1.884E-08 | -1.025E-10 |

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.638616 | 1.0888E-03 | 2.8107E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.01 | mm | 0.156 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 55.45 | mm | 0.222 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 78.84 | mm | 0.315 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the dispersion of the gradient glass only as ν0 = 36, ν1 = 15.443, ν2 = -6.15
  (coefficient of the d line divided by the difference between the F and C lines). So the
  coefficients are listed for the d line only.
- The table was read by an AI from the text of the patent and traced before it was taken.
