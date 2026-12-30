# Compact two-group zoom lens with gradient glass in the front group, embodiment 3

- lens: US4963010A/embodiment-3
- source: US4963010A
- example: Embodiment 3
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a compact camera, with only two groups. The front group has only two lenses, both of
gradient glass, with the stop between them. From Olympus.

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
- Stop: surface 3.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 |
|---|---|---|---|---|---|
| 1 | 1 | 4.6 | 30.95 | 0.379 | 0.222261 |
| 2 | 1.373 | not given | not given | 0.228 | 0.608659 |
| 3 | 1.886 | 5.7 | 17.65 | 0.118 | 1.13939 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5158 | 0.0756 | gradient 1 |  |
| 2 | 1.0131 | 0.0353 | air |  |
| 3 | infinity | 0.1601 | air | stop |
| 4 | -4.122 | 0.1004 | gradient 2 |  |
| 5 | -0.3617 | d5 | air |  |
| 6 | -0.5182 | 0.0907 | 1.57135/52.92 | asphere |
| 7 | -0.462 | 0.1297 | air |  |
| 8 | -0.3381 | 0.0306 | 1.74100/52.68 |  |
| 9 | -1.074 | d9 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.9037E+00 | 1.5575E+01 | 7.4412E+01 | -1.1657E+02 |

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.58755 | -1.2208E+00 | 2.6945E+01 | 2.4687E+02 |
| 1 | 0.4861 | 1.59934 | -1.1785E+00 | 2.5279E+01 | 2.6526E+02 |
| 1 | 0.6563 | 1.5827 | -1.2382E+00 | 2.7633E+01 | 2.3928E+02 |
| 2 | 0.5876 | 1.50698 | -5.4244E-01 | -1.0336E+00 | -1.4764E+01 |
| 2 | 0.4861 | 1.51197 | -5.5742E-01 | 1.24E-01 | 5.7458E+00 |
| 2 | 0.6563 | 1.50475 | -5.3578E-01 | -1.5497E+00 | -2.3908E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 1.373 | mm | 0.00549 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 1.886 | mm | 0.00754 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives all lengths for a focal length of 1 at the short end.
- The table was read by an AI from the text of the patent and traced before it was taken.
