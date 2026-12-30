# Compact two-group zoom lens with gradient glass, example 4

- lens: US5011272A/example-4
- source: US5011272A
- example: Example 4
- type: zoom lens
- elements: 5
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a compact 35 mm camera. The front group is positive, the rear group negative; both
move forward for long focal lengths. One or two lenses are made of gradient glass, whose index
changes with the distance from the axis or along it. This saves lenses and length. The table is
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

| position | focal length | F-number | half field (deg) | d2 | d8 | d10 |
|---|---|---|---|---|---|---|
| 1 | 100 | 4.5 | 28.4 | 4.7 | 61 | 13.0215 |
| 2 | 125 | 4.5 | not given | 16.8 | 41.7 | 32.3509 |
| 3 | 150 | 4.5 | 19.8 | 29.1 | 25.8 | 48.3202 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.529 | 14.48 | gradient 1 |  |
| 2 | 239.663 | d2 | air |  |
| 3 | -101.474 | 4.06 | 1.75520/27.5 |  |
| 4 | 185.957 | 4.69 | air |  |
| 5 | -56.168 | 5.3 | 1.77250/49.6 |  |
| 6 | -59.069 | 5.15 | air |  |
| 7 | 88.121 | 14.11 | 1.69350/53.2 |  |
| 8 | -103.911 | d8 | air |  |
| 9 | -39.232 | 2.7 | 1.77250/49.6 |  |
| 10 | -88.791 | d10 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 |
|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.755 | 1.55066E-06 | 4.79936E-09 | -3.68694E-12 | 4.07973E-15 |
| 1 | 0.4358 | 1.77296 | 3.71719E-06 | 5.29065E-09 | 1.14263E-12 | 1.8071E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 125 | mm | 0.5 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 150 | mm | 0.6 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a focal length of 100 at the short end, as in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
