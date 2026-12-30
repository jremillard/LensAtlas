# Laser beam expander 5 times, potassium bromide and a liquid lens

- lens: US5532880A/table-xi
- source: US5532880A
- example: Table XI, in text.md
- type: laser beam expander
- elements: 4
- surfaces: sphere
- materials: crystal and liquid
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A lens that widens a parallel laser beam 5 times, by Lockheed. Its lenses are of potassium bromide,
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
| 1 | -39.688685 | 3 | 1.559948 / 33.67 | potassium bromide |
| 2 | -193.4583 | 350 | air |  |
| 3 | -561.473238 | 3 | 1.559948 / 33.67 | potassium bromide |
| 4 | 598.944093 | 1.5 | 1.296386 / 100.98 | Cargille liquid 295990 |
| 5 | -147.7829 | 3 | 1.559948 / 33.67 | potassium bromide |
| 6 | -103.989822 | 10 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| beam_expansion | width of the beam behind the lens divided by the width in front |  | 5 |  | 0.2 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table gives an expansion of 4.984. The light leaves parallel within 0.006 dioptres (1/m).
- Table XII of the patent has the indexes of the materials at five other wavelengths, see text.md.
- Aperture: the text says that the laser beam going in is 2 mm wide.
- The table was read by an AI from the text of the patent and traced before it was taken.
