# Compact two-group zoom lens with gradient glass, example 9

- lens: US5011272A/example-9
- source: US5011272A
- example: Example 9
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
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Wavelengths: 0.4358, 0.5876 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d2 | d8 | d10 |
|---|---|---|---|---|
| 1 | 100 | 4.5 | 65.1 | 12.8403 |
| 2 | 125 | 16.5 | 45.8 | 32.2278 |
| 3 | 150 | 28.9 | 30 | 47.7667 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.567 | 12.52 | 1.75500/52.3 |  |
| 2 | 274.136 | d2 | air |  |
| 3 | -60.953 | 4.15 | 1.75520/27.5 |  |
| 4 | 189.516 | 4.92 | air |  |
| 5 | -59.54 | 4.51 | 1.77250/49.6 |  |
| 6 | -44.645 | 5.14 | air |  |
| 7 | 91.298 | 14.75 | 1.69350/53.2 |  |
| 8 | -118.908 | d8 | air |  |
| 9 | -43.433 | 3.11 | gradient 1 |  |
| 10 | -126.467 | d10 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 |
|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.7725 | -1.20697E-04 | 1.38548E-07 | -4.67436E-11 | -7.1542E-16 |
| 1 | 0.4358 | 1.79193 | -1.20697E-04 | 1.38548E-07 | -4.67436E-11 | -7.15422E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 125 | mm | 0.5 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 150 | mm | 0.6 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the third focal length as 250. The surfaces and spaces give 149.7, and the other
  examples go from 100 to 150, so 150 is used.
- Lengths are for a focal length of 100 at the short end, as in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
