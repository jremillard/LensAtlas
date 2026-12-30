# Compact two-group zoom lens with gradient glass, example 3

- lens: US5808811A/example-3
- source: US5808811A
- example: Example 3
- type: zoom lens
- elements: 6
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
- Stop: surface 7.
- Aperture: see the table.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 36.75 | 3.6 | 30.48 | 1.9 | 14.875 | 5.19031 |
| 2 | 70.68 | 5.9 | 17.02 | 7.772 | 6.08 | 28.7501 |
| 3 | 135.82 | 9.85 | 9.05 | 11.973 | 0.449 | 72.0294 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -222.3525 | 2.144 | 1.84666/23.78 |  |
| 2 | 153.7652 | 0.12 | air |  |
| 3 | 19.3933 | 3.0773 | 1.69680/55.53 |  |
| 4 | 110.469 | d4 | air |  |
| 5 | -41.5543 | 4.8827 | gradient 1 |  |
| 6 | 634.1938 | 0.7116 | air |  |
| 7 | infinity | 1.9919 | air | stop |
| 8 | 112.4261 | 6.9769 | gradient 2 |  |
| 9 | -20.4783 | d9 | air |  |
| 10 | -18.4369 | 4.6366 | gradient 3 | asphere |
| 11 | -16.3872 | 2.1753 | air |  |
| 12 | -14.741 | 1.9874 | 1.69680/55.53 |  |
| 13 | -246.2346 | d13 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 8.3268E-06 | 1.5647E-07 | -1.3259E-09 | 6.4565E-12 |

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.8407 | 1.9724E-04 | 5.4363E-06 |
| 2 | 0.5876 | 1.57331 | -7.6013E-04 | -2.4574E-06 |
| 3 | 0.5876 | 1.76493 | 6.5194E-04 | 4.8191E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.75 | mm | 0.147 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 70.68 | mm | 0.283 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 135.82 | mm | 0.543 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the dispersion of the gradient glass only as ν0 = 43.42, ν1 = -3.6893, ν2 =
  19.788 (gradient 1), ν0 = 61.83, ν1 = -36.527, ν2 = -7.1944 (gradient 2), ν0 = 21.19, ν1 = 27.77,
  ν2 = 9665.3 (gradient 3) (coefficient of the d line divided by the difference between the F and C
  lines). So the coefficients are listed for the d line only.
- The table was read by an AI from the text of the patent and traced before it was taken.
