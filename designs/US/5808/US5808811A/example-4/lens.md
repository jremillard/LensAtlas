# Compact two-group zoom lens with gradient glass, example 4

- lens: US5808811A/example-4
- source: US5808811A
- example: Example 4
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
| 1 | 39.01 | 3.6 | 29.01 | 14.19 | 8.43273 |
| 2 | 55.45 | 5.12 | 21.31 | 8.04 | 24.191 |
| 3 | 78.85 | 7.28 | 15.34 | 3.71 | 46.6108 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.39 | 2.9802 | 1.84666/23.78 | asphere |
| 2 | 14.2788 | 4.6417 | air | asphere |
| 3 | 52.7621 | 6.6332 | 1.56384/60.70 |  |
| 4 | -14.7072 | 0.6863 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -118.3925 | 3.7925 | gradient 1 |  |
| 7 | -21.8997 | 4.5167 | air |  |
| 8 | -13.0668 | 3.7968 | 1.77250/49.60 |  |
| 9 | -165.9024 | d9 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.2541E-04 | -7.328E-07 | 1.811E-09 | -4.347E-12 |
| 2 | 0 | -1.1367E-04 | -6.577E-07 | 6.5577E-09 | 3.593E-12 |

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.64587 | 1.1928E-03 | 2.7958E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.01 | mm | 0.156 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 55.45 | mm | 0.222 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 78.85 | mm | 0.315 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the dispersion of the gradient glass only as ν0 = 37, ν1 = 24.684, ν2 = 30.49
  (coefficient of the d line divided by the difference between the F and C lines). So the
  coefficients are listed for the d line only.
- The table was read by an AI from the text of the patent and traced before it was taken.
