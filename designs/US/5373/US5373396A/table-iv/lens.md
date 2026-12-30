# Laser beam expander 5x of plastic and liquid

- lens: US5373396A/table-iv
- source: US5373396A
- example: Table IV, FIG. 7, in text.md
- type: laser beam expander
- elements: 4
- surfaces: sphere
- materials: plastic and liquid
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A lens that widens a parallel laser beam 5 times, by Lockheed. Its lenses are of plastic, with a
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
| 1 | -8.6405 | 3 | 1.590481 / 30.866 | Polystyrene |
| 2 | -15.3841 | 145.649 | air |  |
| 3 | -245.7646 | 3 | 1.590481 / 30.866 | Polystyrene |
| 4 | 82.1563 | 2 | 1.480097 / 43.770 | Cargille liquid 480437 |
| 5 | -54.4036 | 3 | 1.590481 / 30.866 | Polystyrene |
| 6 | -55.7738 | 10 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| beam_expansion | width of the beam behind the lens divided by the width in front |  | 5 |  | 0.02 | printed | title and text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last thickness is a choice of the patent; the light is parallel there.
- The patent also has a table with the indexes of the materials at 587.6, 486.1, 656.3, 435.8 and
  706.5 nm, see text.md.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Aperture: the text says that the laser beam going in is 2 mm wide.
