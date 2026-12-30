# Wide-angle zoom lens with gradient glass, first group negative, example 3

- lens: US4907866A/example-3
- source: US4907866A
- example: Example 3
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a 35 mm camera that starts at a wide angle. The front group is negative, the next
one positive, and their distance shrinks for long focal lengths. One lens is made of gradient glass,
whose index changes with the distance from the axis or along it. This saves lenses. The table is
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

| position | focal length | F-number | half field (deg) | d4 | d14 |
|---|---|---|---|---|---|
| 1 | 100 | 4 | 31 | 90.4271 | 129.278 |
| 2 | 138.9 | 4 | not given | 41.1932 | 155.593 |
| 3 | 188.4 | 4 | 17.7 | 7.9396 | 189.079 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.159 | 5.28 | 1.65160/58.6 |  |
| 2 | 43.253 | 36.49 | air |  |
| 3 | 828.363 | 17.14 | gradient 1 |  |
| 4 | 297.76 | d4 | air |  |
| 5 | 145.269 | 8 | 1.62230/53.2 |  |
| 6 | -420.377 | 0.28 | air |  |
| 7 | 53.378 | 8.08 | 1.60311/60.7 |  |
| 8 | 136.821 | 7.64 | air |  |
| 9 | 177.608 | 11.44 | 1.60311/60.7 |  |
| 10 | 644.746 | 2.09 | air |  |
| 11 | -262.999 | 5.31 | 1.80518/25.4 |  |
| 12 | 52.185 | 6.96 | air |  |
| 13 | 186.667 | 7.75 | 1.67270/32.1 |  |
| 14 | -104.91 | d14 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 | N5 |
|---|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.64769 | -3.379851E-05 | -1.772131E-08 | -7.347091E-12 | 3.960301E-15 | -3.032661E-18 |
| 1 | 0.4358 | 1.67252 | -3.731571E-05 | -1.576371E-08 | -1.051681E-11 | 5.477601E-15 | -3.078831E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 138.9 | mm | 0.556 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 188.4 | mm | 0.754 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints more gradient terms than the first reading had; they were added after a second
  look at the text (N3, N4 and N5 at 0.4358 um).
- Lengths are for a focal length of 100 at the short end, as in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
