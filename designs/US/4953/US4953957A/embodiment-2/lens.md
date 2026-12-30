# Four-lens zoom lens for compact cameras with gradient glass, embodiment 2

- lens: US4953957A/embodiment-2
- source: US4953957A
- example: Embodiment 2
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: radial gradient index, model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a compact 35 mm camera with only four lenses in two groups. Two or three of them are
made of gradient glass whose index changes with the distance from the axis. From Olympus.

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
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.4358, 0.5876 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 |
|---|---|---|---|---|---|
| 1 | 41.2 | 4.6 | 27.65 | 34.28 | 39.42205 |
| 2 | 68 | 5.6 | 17.6 | 2.65 | 56.04046 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.415 | 2 | 1.72500/54.60 |  |
| 2 | 21.134 | 5.473 | air | asphere |
| 3 | 24.659 | 3.847 | 1.83012/33.00 |  |
| 4 | 36.353 | d4 | air |  |
| 5 | 39.366 | 6.121 | gradient 1 |  |
| 6 | -114.509 | 27.032 | air |  |
| 7 | -17.773 | 3.524 | gradient 2 |  |
| 8 | -21.498 | d8 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | -4.1157E-07 | -9.9328E-10 |

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.64 | -1.0162E-04 | -5.2028E-08 | -5.5556E-10 |
| 1 | 0.4358 | 1.6531 | -7.2435E-05 | 2.9461E-08 | 7.7148E-11 |
| 2 | 0.5876 | 1.83757 | -1.2083E-03 | 1.0795E-06 | 2.2768E-09 |
| 2 | 0.4358 | 1.88279 | -1.212E-03 | 1.073E-06 | 2.2769E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 41.2 | mm | 0.165 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 68 | mm | 0.272 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
