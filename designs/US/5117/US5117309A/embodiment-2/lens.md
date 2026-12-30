# Zoom lens with gradient glass, large zoom range, embodiment 2

- lens: US5117309A/embodiment-2
- source: US5117309A
- example: Embodiment 2
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens with a large zoom range for compact and video cameras. One or two lenses are made of
gradient glass. The index and the dispersion change together with the distance from the axis, so a
single lens can be free of color and no pair of lenses with opposite power is needed. From Olympus.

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
- Stop: surface 12.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d16 | d20 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 4.65 | 30.86 | 2.371 | 8.608 | 6.99962 |
| 2 | 60.5 | not given | not given | 7.992 | 4.106 | 20.7411 |
| 3 | 101.15 | 6.73 | 12.07 | 11.17 | 1.001 | 43.9484 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.2003 | 1.0763 | 1.83481/42.72 |  |
| 2 | 20.2435 | 2.8423 | 1.69680/56.49 |  |
| 3 | 41.015 | 0.12 | air |  |
| 4 | 13.3301 | 2.6237 | 1.61700/62.79 | asphere |
| 5 | 52.0159 | d5 | air |  |
| 6 | -18.2228 | 0.801 | 1.77250/49.66 |  |
| 7 | 166.7294 | 0.1905 | air |  |
| 8 | 24.9822 | 1.2 | 1.84666/23.78 |  |
| 9 | 19.8651 | 0.12 | air |  |
| 10 | 13.6936 | 2 | 1.56384/60.69 |  |
| 11 | -37.2425 | 0.4673 | air |  |
| 12 | infinity | 1.3253 | air | stop |
| 13 | -67.611 | 1.2 | 1.80400/46.57 |  |
| 14 | -50.3303 | 0.7686 | air |  |
| 15 | 89.3118 | 2.8638 | gradient 1 |  |
| 16 | -29.7033 | d16 | air |  |
| 17 | -15.2886 | 1.2521 | gradient 2 |  |
| 18 | -61.8509 | 3.9186 | air |  |
| 19 | -10.9575 | 1.2522 | 1.77250/49.66 |  |
| 20 | -19.9448 | d20 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | -1.1828E-05 | -4.6928E-08 | -2.5549E-10 |

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.60311 | 3.0558E-05 | 2.6465E-05 | 6.1278E-07 |
| 1 | 0.4861 | 1.61002 | 3.1438E-05 | 2.7518E-05 | 6.2627E-07 |
| 1 | 0.6563 | 1.60008 | 3.0181E-05 | 2.6014E-05 | 6.07E-07 |
| 2 | 0.5876 | 1.69895 | -1.5538E-03 | -1.0118E-05 | 3.1305E-08 |
| 2 | 0.4861 | 1.71543 | -1.893E-03 | -4.6999E-06 | -6.6162E-09 |
| 2 | 0.6563 | 1.69223 | -1.4114E-03 | -1.244E-05 | 4.7557E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 60.5 | mm | 0.242 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 101.15 | mm | 0.405 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 9 is missing in the text of the table (r_9 = is followed by d_9). It is
  calculated from the three printed focal lengths, which one radius makes right together: 19.8651.
  Embodiment 10, a close relative, has 21.9566 there.
- The table was read by an AI from the text of the patent and traced before it was taken.
