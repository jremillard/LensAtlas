# Fast video zoom lens with gradient glass, example 12

- lens: US5054898A/example-12
- source: US5054898A
- example: Example 12
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A very fast zoom lens for a video camera, with a zoom range of 5.7. The front group is a single lens
that is made of gradient glass, whose index changes with the distance from the axis. The table is
scaled to a focal length of 100 at the wide end. From Canon.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.4358, 0.5876 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d7 | d9 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 1.22 | 25.6 | 23.22 | 259.04 | 35.91 | 88.9085 |
| 2 | 280 | not given | not given | 198.16 | 64.26 | 57.76 | 88.4614 |
| 3 | 570 | 1.38 | 4.35 | 270.86 | 30.84 | 16.48 | 88.9075 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 467.165 | 83.86 | gradient 1 |  |
| 2 | -3592.723 | d2 | air |  |
| 3 | 1029.617 | 11.36 | 1.77250/49.6 |  |
| 4 | 160.158 | 43.84 | air |  |
| 5 | -201.139 | 11.36 | 1.73500/49.8 |  |
| 6 | 201.214 | 36.36 | 1.84666/23.9 |  |
| 7 | -3637.674 | d7 | air |  |
| 8 | -250.112 | 11.36 | 1.69680/55.5 |  |
| 9 | -3182.667 | d9 | air |  |
| 10 | 723.855 | 47.73 | 1.71300/53.8 |  |
| 11 | -291.076 | 2.27 | air |  |
| 12 | infinity | 68.18 | 1.51633/64.1 |  |
| 13 | infinity | 54.55 | air |  |
| 14 | 515.3 | 34 | 1.71700/47.9 |  |
| 15 | -1643.2 | 32 | air |  |
| 16 | -201.2 | 11 | 1.84666/23.9 |  |
| 17 | -405.7 | 2 | air |  |
| 18 | 205.2 | 44 | 1.69680/55.5 |  |
| 19 | 961 | 93 | air |  |
| 20 | 431.4 | 13 | 1.80518/25.4 |  |
| 21 | 130.1 | 30 | air |  |
| 22 | -1830.6 | 28 | 1.51633/64.1 |  |
| 23 | -283.8 | 2 | air |  |
| 24 | 174.9 | 48 | 1.64850/53.0 |  |
| 25 | -621.303 | 23 | air |  |
| 26 | infinity | 63 | 1.51633/64.1 |  |
| 27 | infinity | d27 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 | N5 |
|---|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.7575 | -7.37231E-07 | -1.29933E-12 | 5.09973E-17 | -7.89179E-22 | 8.00488E-27 |
| 1 | 0.4358 | 1.77418 | -5.3361E-07 | -7.61728E-13 | 4.25631E-16 | -1.38523E-20 | 2.27105E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.5 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 280 | mm | 0.5 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 570 | mm | 0.5 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a focal length of 100 at the short end, as in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
