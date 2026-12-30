# Compact two-group zoom lens with gradient glass, example 1

- lens: US5808811A/example-1
- source: US5808811A
- example: Example 1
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
| 1 | 39.01 | 3.6 | 29.01 | 16.088 | 4.45784 |
| 2 | 72.3 | 5.87 | 16.67 | 6.467 | 33.9125 |
| 3 | 133.78 | 9.5 | 9.18 | 1.286 | 88.3083 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.8987 | 2.7744 | 1.84666/23.78 | asphere |
| 2 | 19.3356 | 3.7238 | air | asphere |
| 3 | 83.178 | 6.6456 | gradient 1 |  |
| 4 | -15.3783 | 0.1 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -146.794 | 5.3221 | gradient 2 | asphere |
| 7 | -37.4853 | 5.5968 | air | asphere |
| 8 | -11.9204 | 4.0993 | 1.77250/49.60 |  |
| 9 | -42.6851 | d9 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.1999E-04 | -7.0203E-07 | 2.285E-09 | 3.8162E-15 |
| 2 | 0 | -1.0246E-04 | -5.2145E-07 | 6.5715E-09 | 3.793E-13 |
| 6 | 0 | 3.8168E-05 | 4.74E-09 | 7.9294E-10 | 1.0991E-13 |
| 7 | 0 | 3.3331E-06 | -2.6277E-08 | -9.6421E-10 | 1.0146E-13 |

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.56337 | 9.7518E-05 | 1.0454E-06 |
| 2 | 0.5876 | 1.57499 | 4.9692E-04 | 1.5545E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.01 | mm | 0.156 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 72.3 | mm | 0.289 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 133.78 | mm | 0.535 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the radius of surface 7 as "r7 - = 37.4853". The minus sign belongs to the
  number, as in example 2 (-37.4942).
- The table prints the radius of surface 8 as 42.6851, the same number as that of surface 9 without
  its sign. Example 2, which is nearly the same lens, has -11.9237. With -11.9204 all three focal
  lengths and all three back distances of the heading (4.46, 33.91 and 88.31 mm) follow to 0.02 %.
  This value is calculated here, not printed.
- The patent gives the dispersion of the gradient glass only as ν0 = 60, ν1 = 8.6905, ν2 = 63.16
  (gradient 1), ν0 = 37, ν1 = 98.014, ν2 = 30.49 (gradient 2) (coefficient of the d line divided by
  the difference between the F and C lines). So the coefficients are listed for the d line only.
- The table was read by an AI from the text of the patent and traced before it was taken.
