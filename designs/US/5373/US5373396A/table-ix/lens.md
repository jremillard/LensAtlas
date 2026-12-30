# Laser beam expander 10x of plastic and liquid

- lens: US5373396A/table-ix
- source: US5373396A
- example: Table IX, FIG. 17, in text.md
- type: laser beam expander
- elements: 4
- surfaces: sphere
- materials: plastic and liquid
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A lens that widens a parallel laser beam 10 times, by Lockheed. Its lenses are of plastic, with a
thin layer of liquid between two of them. It works for all colors between 0.4 and 0.8 micrometers
without focusing again.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 2.
- Field: not given in the text.
- Image plane: none, the light leaves parallel. The last thickness is the one of the patent.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.9087 | 3 | 1.585470 / 29.909 | Polycarbonate |
| 2 | -28.9858 | 272.3082 | air |  |
| 3 | -504.7294 | 3 | 1.585470 / 29.909 | Polycarbonate |
| 4 | -1032.8888 | 2 | 1.676295 / 19.644 | Cargille liquid 676196 |
| 5 | 140.0307 | 3 | 1.585470 / 29.909 | Polycarbonate |
| 6 | -116.0882 | 10 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| beam_expansion | width of the beam behind the lens divided by the width in front |  | 10 |  | 0.5 | printed | title and text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last thickness is a choice of the patent; the light is parallel there.
- The patent also has a table with the indexes of the materials at 587.6, 486.1, 656.3, 435.8 and
  706.5 nm, see text.md.
- The table gives an expansion of 9.884.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Aperture: the text says that the laser beam going in is 2 mm wide.
