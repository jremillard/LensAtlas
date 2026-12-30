# Compact two-group zoom lens with gradient glass, example 2

- lens: US5808811A/example-2
- source: US5808811A
- example: Example 2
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
| 1 | 39.01 | 3.6 | 29.01 | 16.0835 | 4.4511 |
| 2 | 72.3 | 5.87 | 16.67 | 6.4655 | 33.8907 |
| 3 | 133.78 | 9.5 | 9.18 | 1.2864 | 88.2521 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.8624 | 2.7745 | 1.84666/23.78 | asphere |
| 2 | 19.3414 | 3.7238 | air | asphere |
| 3 | 83.5721 | 6.6454 | gradient 1 |  |
| 4 | -15.3854 | 0.1 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -146.6621 | 5.3219 | gradient 2 | asphere |
| 7 | -37.4942 | 5.5968 | air |  |
| 8 | -11.9237 | 4.1001 | 1.77250/49.60 |  |
| 9 | -42.735 | d9 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.2029E-04 | -8.8969E-07 | 6.807E-09 | -2.5204E-11 |
| 2 | 0 | -1.0338E-04 | -8.4262E-07 | 1.5758E-08 | -5.9487E-11 |
| 6 | 0 | 3.6152E-05 | -1.8326E-07 | 7.0651E-09 | -3.6443E-11 |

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

- The table prints the middle value of d5 as 4.4655. With it the focal length is 87.9 instead of
  72.3 mm. 6.4655 gives the printed focal length and back distance (example 1 has 6.4670), so it is
  corrected here.
- The table prints A10 of surface 1 as +2.5204 x 10^-11. With it the axial rays of the long end miss
  each other by 24 waves, with the minus sign by 0.1 wave, and the other positions improve too. So
  the sign is corrected here.
- The patent gives the dispersion of the gradient glass only as ν0 = 60, ν1 = 8.6905, ν2 = 63.16
  (gradient 1), ν0 = 37, ν1 = 98.014, ν2 = 30.49 (gradient 2) (coefficient of the d line divided by
  the difference between the F and C lines). So the coefficients are listed for the d line only.
- The table was read by an AI from the text of the patent and traced before it was taken.
