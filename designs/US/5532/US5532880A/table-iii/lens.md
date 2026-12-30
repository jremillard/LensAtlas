# Laser beam expander 5 times, barium fluoride and a liquid lens

- lens: US5532880A/table-iii
- source: US5532880A
- example: Table III, in text.md
- type: laser beam expander
- elements: 4
- surfaces: sphere
- materials: crystal and liquid
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A lens that widens a parallel laser beam 5 times, by Lockheed. Its lenses are of barium fluoride,
with a thin layer of liquid between two of them. It works from the ultraviolet to the near infrared
without focusing again. From the patent "Laser beam expanders".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 2.
- Field: not given in the text.
- Image plane: none, the light leaves parallel. The last thickness is a choice, 10 mm.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.769407 | 3 | 1.474563 / 81.77 | barium fluoride |
| 2 | -96.84713 | 300 | air |  |
| 3 | -345.096979 | 3 | 1.474563 / 81.77 | barium fluoride |
| 4 | -107.736357 | 0.5 | 1.401102 / 51.43 | Cargille liquid 400513 |
| 5 | -489.432125 | 3 | 1.474563 / 81.77 | barium fluoride |
| 6 | -139.750445 | 10 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| beam_expansion | width of the beam behind the lens divided by the width in front |  | 5 |  | 0.2 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table gives an expansion of 4.864. The light leaves parallel within 0.007 dioptres (1/m).
- Table IV of the patent has the indexes of the materials at five other wavelengths, see text.md.
- Aperture: the text says that the laser beam going in is 2 mm wide.
- The table was read by an AI from the text of the patent and traced before it was taken.
