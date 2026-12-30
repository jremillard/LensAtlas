# Zoom beam expander for laser scanners, 3 to 9 times, embodiment 1

- lens: US4353617A/embodiment-1
- source: US4353617A
- example: Embodiment 1, FIG. 3, in text.md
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
| 1 | 6.885 | 82.7 |
| 2 | 4.313 | 88.281 |
| 3 | 1.742 | 90.141 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.105 | 3 | 1.50938 / 64.15 |  |
| 2 | 26.02 | d2 | air |  |
| 3 | -14.477 | 2 | 1.72079 / 27.79 |  |
| 4 | 5.571 | d4 | air |  |
| 5 | 2243.14 | 4 | 1.74048 / 26.55 |  |
| 6 | 82.076 | 3.686 | air |  |
| 7 | 166.081 | 5 | 1.50938 / 64.15 |  |
| 8 | -37.369 | 10 | air |  |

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

- Thickness 5: printed as "40", the decimal point is lost. With 4.0 the focal length of the third
  group is 113.838 (printed 113.839).
- The focal length of the second group is printed as -5.375. The table gives -5.357, two digits
  changed places; the expansions fit.
- Focal lengths of the three groups, printed: 18.214, -5.375, 113.839. The table gives the same
  numbers except for the second.
- The patent also gives the index at 632.8 nm, for a helium neon laser, see text.md. The light is
  parallel behind the lens at 850 nm.
- The range is given as 1 to 10 times. The table has only 3, 6 and 9 times.
- The table was read by an AI from the text of the patent and traced before it was taken.
