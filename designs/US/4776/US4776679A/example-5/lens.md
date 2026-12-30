# Compact zoom lens with gradient glass, f = 100 to 200, example 5

- lens: US4776679A/example-5
- source: US4776679A
- example: Example 5
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a 35 mm camera. The front group is negative. Two of the positive lenses are made of
gradient glass. The table is scaled to a focal length of 100 at the wide end. From Canon.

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

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 100 | 3.5 | 31.72 | 77.0198 | 4.9553 |
| 2 | 140 | not given | not given | 39.0995 | 27.9256 |
| 3 | 200 | 4.5 | 17.175 | 10.6593 | 62.381 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.442 | 4.27 | 1.69680/55.5 |  |
| 2 | 45.721 | 25.58 | air |  |
| 3 | -223.812 | 3.72 | 1.69680/55.5 |  |
| 4 | 458.898 | 1.1 | air |  |
| 5 | 69.535 | 7.35 | 1.75520/27.5 |  |
| 6 | 98.647 | d6 | air |  |
| 7 | 63.894 | 19.38 | gradient 1 |  |
| 8 | 182.79 | 22.76 | air |  |
| 9 | 253.153 | 7.28 | gradient 2 |  |
| 10 | -3226.156 | d10 | air |  |
| 11 | 1408.323 | 4.13 | 1.48749/70.2 |  |
| 12 | 264.158 | 107.9833 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 |
|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.63854 | -1.59742E-04 | -6.11417E-08 | -2.20806E-11 | -1.40928E-14 |
| 1 | 0.4358 | 1.65292 | -1.57014E-04 | -6.20127E-08 | -1.15164E-11 | -2.18006E-14 |
| 2 | 0.5876 | 1.58313 | 3.53334E-04 | 3.46552E-07 | 2.07317E-10 | 1.51309E-13 |
| 2 | 0.4358 | 1.59529 | 3.59411E-04 | 3.8565E-07 | 4.5463E-12 | 4.54978E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 140 | mm | 0.56 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 200 | mm | 0.8 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a focal length of 100 at the short end, as in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
