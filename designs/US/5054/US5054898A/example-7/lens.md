# Zoom lens with gradient glass, example 7

- lens: US5054898A/example-7
- source: US5054898A
- example: Example 7
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a 35 mm camera. The front group is a single cemented pair, whose first lens is made
of gradient glass, whose index changes along the axis. The table is scaled to a focal length of 100
at the wide end. From Canon.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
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

| position | focal length | F-number | half field (deg) | d3 | d8 | d11 |
|---|---|---|---|---|---|---|
| 1 | 100 | 4 | 16.8 | 2.6089 | 47.4855 | 23.2529 |
| 2 | 200 | 4 | not given | 47.7099 | 22.642 | 2.9954 |
| 3 | 290 | 4 | 5.7 | 61.7243 | 0.2602 | 11.3628 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 128.849 | 15.13 | gradient 1 |  |
| 2 | -96.127 | 3.34 | 1.80518/25.4 |  |
| 3 | -201.366 | d3 | air |  |
| 4 | -955.234 | 2.09 | 1.71300/53.8 |  |
| 5 | 61.318 | 5.19 | air |  |
| 6 | -72.719 | 2.09 | 1.71300/53.8 |  |
| 7 | 58.598 | 4.73 | 1.84666/23.9 |  |
| 8 | 1250.516 | d8 | air |  |
| 9 | 140.05 | 8.08 | 1.51633/64.1 |  |
| 10 | -44.832 | 2.09 | 1.75520/27.5 |  |
| 11 | -81.014 | d11 | air |  |
| 12 | 52.943 | 6.27 | 1.61272/56.8 |  |
| 13 | -6049.18 | 7.71 | air |  |
| 14 | -219.08 | 2.78 | 1.80518/25.4 |  |
| 15 | 1076.434 | 63.62 | air |  |
| 16 | -28.135 | 2.78 | 1.80610/40.9 |  |
| 17 | -58.485 | 0.28 | air |  |
| 18 | 311.033 | 5.01 | 1.59551/37.9 |  |
| 19 | -75.128 | 57.30415 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 1 | 0.5876 | N00 | 1.60311 |
| 1 | 0.5876 | N01 | -1.51742E-03 |
| 1 | 0.5876 | N02 | 2.29202E-04 |
| 1 | 0.5876 | N03 | -3.95658E-06 |
| 1 | 0.4358 | N00 | 1.61639 |
| 1 | 0.4358 | N01 | -1.39973E-03 |
| 1 | 0.4358 | N02 | 2.59689E-04 |
| 1 | 0.4358 | N03 | -6.43431E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 290 | mm | 1.16 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a focal length of 100 at the short end, as in the patent.
- For the lens graded along the axis the distance counts from its front vertex, as in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
