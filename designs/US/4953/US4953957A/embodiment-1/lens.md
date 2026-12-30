# Four-lens zoom lens for compact cameras with gradient glass, embodiment 1

- lens: US4953957A/embodiment-1
- source: US4953957A
- example: Embodiment 1
- type: zoom lens
- elements: 4
- surfaces: sphere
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
| 1 | 41.2 | 4.6 | 27.65 | 14.665 | 8.843253 |
| 2 | 78.5 | 5.5 | 15.4 | 4.553 | 46.02317 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115.019 | 2.602 | gradient 1 |  |
| 2 | 47.355 | 12.141 | air |  |
| 3 | 49.136 | 5.79 | gradient 2 |  |
| 4 | -23.793 | d4 | air |  |
| 5 | -38.598 | 4.317 | gradient 3 |  |
| 6 | -21.592 | 5.902 | air |  |
| 7 | -14.143 | 4.094 | 1.834/42.7 |  |
| 8 | -75.172 | d8 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.8061 | -7.8632E-04 | 8.6199E-06 |
| 1 | 0.4358 | 1.82787 | -7.6891E-04 | 8.9571E-06 |
| 2 | 0.5876 | 1.54771 | -3.3561E-04 | -1.2398E-06 |
| 2 | 0.4358 | 1.55827 | -3.2725E-04 | -1.2306E-06 |
| 3 | 0.5876 | 1.85026 | 8.3455E-04 | 3.4257E-07 |
| 3 | 0.4358 | 1.8807 | 8.6513E-04 | 7.797E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 41.2 | mm | 0.165 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 78.5 | mm | 0.314 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
