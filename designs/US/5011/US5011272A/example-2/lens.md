# Compact two-group zoom lens with gradient glass, example 2

- lens: US5011272A/example-2
- source: US5011272A
- example: Example 2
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
- Index of the gradients with a column N0: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance
  from the axis. It does not change along the axis.
- Index of the gradients with the columns term and value: n(r, z) = sum of N_ij r^i z^j. The term
  N20 is the coefficient of r², N01 the one of z. r is the distance from the axis, z is measured
  from the vertex of the surface where the glass begins, positive to the right.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.4358, 0.5876 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 100 | 4.5 | 28.4 | 61.5 | 10.1177 |
| 2 | 150 | not given | not given | 38.1 | 58.7499 |
| 3 | 200 | 5.6 | 15.15 | 26.4 | 107.396 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.428 | 6.83 | gradient 1 |  |
| 2 | 129.633 | 6.01 | air |  |
| 3 | -99.596 | 7.67 | 1.717360/29.5 |  |
| 4 | 19847.175 | 9.34 | air |  |
| 5 | 1097.688 | 6.26 | gradient 2 |  |
| 6 | -48.202 | d6 | air |  |
| 7 | -43.256 | 6.5 | 1.717360/29.5 |  |
| 8 | -36.492 | 10 | air |  |
| 9 | -35.573 | 3.75 | 1.701540/41.2 |  |
| 10 | -200.192 | d10 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 |
|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.7725 | -2.21492E-05 | 2.22757E-07 | 1.61264E-10 | 3.28907E-13 |
| 1 | 0.4358 | 1.79193 | -1.64385E-05 | 1.89956E-07 | 3.02218E-10 | 2.38641E-13 |

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 2 | 0.5876 | N00 | 1.6978 |
| 2 | 0.5876 | N01 | -1.09877E-03 |
| 2 | 0.5876 | N02 | 9.56637E-06 |
| 2 | 0.5876 | N03 | 1.0007E-07 |
| 2 | 0.4358 | N00 | 1.71205 |
| 2 | 0.4358 | N01 | -7.35429E-04 |
| 2 | 0.4358 | N02 | -6.71156E-07 |
| 2 | 0.4358 | N03 | 9.05102E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 150 | mm | 0.6 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 200 | mm | 0.8 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a focal length of 100 at the short end, as in the patent.
- For the lens graded along the axis the distance counts from its front vertex, as in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
