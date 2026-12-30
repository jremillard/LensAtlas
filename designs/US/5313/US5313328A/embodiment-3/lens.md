# Video zoom lens with one gradient-glass lens, embodiment 3

- lens: US5313328A/embodiment-3
- source: US5313328A
- example: Embodiment 3
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A fast zoom lens for a video camera. One lens is made of gradient glass, whose surfaces and whose
material act against each other: the lens has hardly any power, but it corrects the aberrations of
the others. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 17.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 8 | 1.2 | 26.55 | 1.363 | 24.038 | 5.808 |
| 2 | 22 | not given | not given | 17.613 | 7.432 | 6.164 |
| 3 | 56 | 1.4 | 4.1 | 25.97 | 4.973 | 0.265 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.5724 | 1.4143 | 1.80518/25.43 |  |
| 2 | 38.6126 | 7.1207 | 1.60311/60.70 |  |
| 3 | -205.7685 | 0.1 | air |  |
| 4 | 34.6038 | 5.1257 | 1.60311/60.70 |  |
| 5 | 137.9357 | d5 | air |  |
| 6 | 827.7406 | 1.0715 | 1.77250/49.66 |  |
| 7 | 15.2335 | 3.5929 | air |  |
| 8 | -37.2252 | 0.9968 | 1.69680/55.52 |  |
| 9 | 15.0046 | 3.2449 | gradient 1 |  |
| 10 | 130.1 | d10 | air |  |
| 11 | -17.7121 | 0.9693 | 1.70154/41.21 |  |
| 12 | -272.4497 | d12 | air |  |
| 13 | 142.0713 | 2.6797 | 1.77250/49.66 |  |
| 14 | -34.8054 | 0.1162 | air |  |
| 15 | infinity | 9 | 1.51633/64.15 |  |
| 16 | infinity | 2.3 | air |  |
| 17 | infinity | 2.3808 | air | stop |
| 18 | 52.5312 | 3.629 | 1.69680/55.52 |  |
| 19 | -52.1216 | 0.1217 | air |  |
| 20 | 27.6567 | 2.8838 | 1.69680/55.52 |  |
| 21 | 232.2327 | 1.6887 | air |  |
| 22 | -38.3728 | 1.2538 | 1.78472/25.68 |  |
| 23 | -285.6911 | 8.795 | air |  |
| 24 | -796.4295 | 1.1534 | 1.78472/25.68 |  |
| 25 | 34.6547 | 1.8006 | air |  |
| 26 | 111.5097 | 1.1449 | 1.78472/25.68 |  |
| 27 | 28.0593 | 1.1302 | air |  |
| 28 | 123.6443 | 3.2185 | 1.71300/53.84 |  |
| 29 | -21.6307 | 0.1432 | air |  |
| 30 | 17.2534 | 3.0079 | 1.71300/53.84 |  |
| 31 | 118.5841 | 2.9276 | air |  |
| 32 | infinity | 7.3 | 1.51633/64.15 |  |
| 33 | infinity | 5.112712 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.84666 | -3.8951E-05 | -6.4172E-07 | -1.1602E-08 |
| 1 | 0.4861 | 1.8721 | -4.0314E-05 | -6.6418E-07 | -1.2008E-08 |
| 1 | 0.6563 | 1.83649 | -3.8367E-05 | -6.3209E-07 | -1.1428E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8 | mm | 0.032 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 22 | mm | 0.088 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 56 | mm | 0.224 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
