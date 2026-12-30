# Zoom lens with a shortened rear group of gradient glass, example 3

- lens: US4776679A/example-3
- source: US4776679A
- example: Example 3
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a 35 mm camera. Four of its seven lenses are made of gradient glass, three with the
index changing with the distance from the axis and one along the axis. The table is scaled to a
focal length of 100 at the wide end. From Canon.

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

| position | focal length | F-number | half field (deg) | d3 | d5 | d14 |
|---|---|---|---|---|---|---|
| 1 | 100 | 4.5 | 15.5 | 0.7249 | 19.636 | 48.6645 |
| 2 | 160 | 4.5 | not given | 47.4124 | 12.7996 | 48.6946 |
| 3 | 250 | 4.5 | 6.35 | 75.4248 | 2.5449 | 48.7473 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106.084 | 3.32 | 1.80518/25.4 |  |
| 2 | 58.076 | 11.88 | 1.62374/47.1 |  |
| 3 | -489.144 | d3 | air |  |
| 4 | 1045.216 | 11.68 | gradient 1 |  |
| 5 | -273.849 | d5 | air |  |
| 6 | 323.215 | 6.6 | gradient 2 |  |
| 7 | -74.986 | 0.13 | air |  |
| 8 | 30.128 | 6.72 | gradient 3 |  |
| 9 | -73.105 | 1.92 | 1.72151/29.2 |  |
| 10 | 397.026 | 28.66 | air |  |
| 11 | -55.865 | 2.19 | gradient 4 |  |
| 12 | -62.834 | 16.63 | air |  |
| 13 | -26.147 | 2.55 | 1.51728/69.6 |  |
| 14 | -66.609 | d14 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 |
|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.51633 | 1.20582E-03 | 2.17677E-07 | 8.81288E-11 | 3.44547E-14 |
| 1 | 0.4358 | 1.52621 | 1.20921E-03 | 2.15365E-07 | 1.35241E-11 | -3.86704E-13 |
| 2 | 0.5876 | 1.62041 | 1.31092E-04 | 1.83723E-07 | 2.97786E-10 | 3.60954E-13 |
| 2 | 0.4358 | 1.63316 | 1.59485E-04 | 2.54635E-07 | 2.17559E-10 | 6.92295E-13 |
| 4 | 0.5876 | 1.51633 | 6.19898E-04 | 2.48844E-06 | 4.66251E-09 | 1.04867E-12 |
| 4 | 0.4358 | 1.52621 | 5.73366E-04 | 2.6042E-06 | 2.63683E-09 | 1.17387E-11 |

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 3 | 0.5876 | N00 | 1.63854 |
| 3 | 0.5876 | N01 | -8.10577E-03 |
| 3 | 0.5876 | N02 | 3.54976E-04 |
| 3 | 0.5876 | N03 | -4.23447E-05 |
| 3 | 0.4358 | N00 | 1.65292 |
| 3 | 0.4358 | N01 | -7.85935E-03 |
| 3 | 0.4358 | N02 | 3.67316E-04 |
| 3 | 0.4358 | N03 | -6.08825E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 160 | mm | 0.64 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 250 | mm | 1 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Table 3.3 calls the gradient of the fifth lens N5(h), but table 3.1 has N5(x), along the axis.
  Only the second makes the printed focal lengths.
- Lengths are for a focal length of 100 at the short end, as in the patent.
- For the lens graded along the axis the distance counts from its front vertex, as in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
