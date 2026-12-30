# Zoom beam expander for laser scanners, 3 to 9 times, embodiment 5

- lens: US4353617A/embodiment-5
- source: US4353617A
- example: Embodiment 5, FIG. 7, in text.md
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
minus, plus and minus, are moved against each other.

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

| position | d2 | d6 |
|---|---|---|
| 1 | 78.989 | 41.037 |
| 2 | 126.836 | 12.089 |
| 3 | 174.683 | 2.44 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.445 | 2 | 1.70900 / 28.46 |  |
| 2 | 4.226 | d2 | air |  |
| 3 | -165.603 | 5 | 1.50938 / 64.15 |  |
| 4 | -39.892 | 1 | air |  |
| 5 | 94.17 | 5 | 1.50938 / 64.15 |  |
| 6 | -128.497 | d6 | air |  |
| 7 | 52.34 | 5 | 1.63295 / 33.8 |  |
| 8 | 21.46 | 10 | air |  |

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

- Surface 8: the radius is printed as -21.460. It is +21.460: only then the third group has the
  printed focal length -61.315.
- Focal lengths of the three groups, printed: -18.573, 52.632, -61.315. The table gives the same
  numbers.
- The patent also gives the index at 632.8 nm, for a helium neon laser, see text.md. The light is
  parallel behind the lens at 850 nm.
- The range is given as 1 to 10 times. The table has only 3, 6 and 9 times.
- The table was read by an AI from the text of the patent and traced before it was taken.
