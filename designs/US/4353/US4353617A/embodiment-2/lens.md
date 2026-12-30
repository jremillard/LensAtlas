# Zoom beam expander for laser scanners, 3 to 9 times, embodiment 2

- lens: US4353617A/embodiment-2
- source: US4353617A
- example: Embodiment 2, FIG. 4, in text.md
- type: laser beam expander
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.85
- reading: AI

## Description

A lens by Canon for laser printers and scanners. It widens a parallel laser beam by an amount that
can be changed while it runs, so the spot on the paper can be made larger or smaller. Three groups,
plus, minus and plus, are moved against each other.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 850 nm. The Abbe number is the one of the d line.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves parallel. The last thickness is a choice.

| position | d2 | d4 |
|---|---|---|
| 1 | 23.568 | 49.006 |
| 2 | 17.139 | 50.435 |
| 3 | 10.711 | 50.911 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.042 | 3 | 1.50938 / 64.15 |  |
| 2 | -46.898 | d2 | air |  |
| 3 | -22.38 | 2 | 1.78173 / 25.43 |  |
| 4 | 4.095 | d4 | air |  |
| 5 | 1593.26 | 4 | 1.78173 / 25.43 |  |
| 6 | 44.207 | 4.065 | air |  |
| 7 | 86.711 | 6 | 1.54029 / 62.83 |  |
| 8 | -24.734 | 10 | air |  |

Materials are index at 850 nm / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| beam_expansion_1 | width of the beam behind the lens divided by the width in front | position 1 | 3 |  | 0.012 | printed | table of the air spaces |
| beam_expansion_2 | width of the beam behind the lens divided by the width in front | position 2 | 6 |  | 0.024 | printed | table of the air spaces |
| beam_expansion_3 | width of the beam behind the lens divided by the width in front | position 3 | 9 |  | 0.036 | printed | table of the air spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Thickness 3: printed as "20", the decimal point is lost. With 2.0 the focal length of the second
  group fits.
- Focal lengths of the three groups, printed: 36.429, -4.286, 72.858. The table gives the same
  numbers.
- The patent also gives the index at 632.8 nm, for a helium neon laser, see text.md. The light is
  parallel behind the lens at 850 nm.
- The range is given as 1 to 10 times. The table has only 3, 6 and 9 times.
- The table was read by an AI from the text of the patent and traced before it was taken.
