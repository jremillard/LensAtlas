# Four-lens zoom lens for compact cameras with gradient glass, embodiment 3

- lens: US4953957A/embodiment-3
- source: US4953957A
- example: Embodiment 3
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
| 1 | 41.2 | 4.6 | 27.65 | 34.72 | 38.49483 |
| 2 | 68 | 5.7 | 17.6 | 3.43 | 54.93379 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.601 | 2 | 1.73824/54.60 |  |
| 2 | 21.981 | 5.474 | air |  |
| 3 | 25.333 | 3.845 | 1.83002/33.00 |  |
| 4 | 37.768 | d4 | air |  |
| 5 | 36.328 | 6.908 | gradient 1 |  |
| 6 | -128.617 | 26.709 | air |  |
| 7 | -16.183 | 2.769 | gradient 2 |  |
| 8 | -19.119 | d8 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.62506 | -1.0392E-04 | -4.4458E-08 | -3.532E-10 |
| 1 | 0.4358 | 1.63716 | -7.9195E-05 | 7.9952E-08 | -8.9957E-10 |
| 2 | 0.5876 | 1.83757 | -1.3378E-03 | 1.4051E-06 | 3.2887E-09 |
| 2 | 0.4358 | 1.88279 | -1.3392E-03 | 1.3198E-06 | 3.7192E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 41.2 | mm | 0.165 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 68 | mm | 0.272 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints more gradient terms than the first reading had; they were added after a second
  look at the text (N3 of gradient 2 at 0.4358 um).
- The table was read by an AI from the text of the patent and traced before it was taken.
