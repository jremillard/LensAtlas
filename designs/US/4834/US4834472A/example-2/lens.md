# Infrared laser beam expander, 2 elements, 2.2x

- lens: US4834472A/example-2
- source: US4834472A
- example: Example 2 in text.md
- type: laser beam expander
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 10.6
- reading: AI

## Description

A beam expander for the infrared light of a carbon dioxide laser, by Pilkington. A lens of germanium
and one of zinc selenide widen the beam 2.2 times and keep it parallel when the temperature changes.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 10.6 µm: germanium 4.00324, zinc selenide 2.40655. The Abbe number (868 and
  57.9) is the one of the patent for the infrared.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: 30.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -330.342 | 3.75 | 2.40655 / 57.9 | element 1 |
| 2 | -75.958 | 36.831 | air |  |
| 3 | -34.48 | 2 | 4.00324 / 868 | element 2 |
| 4 | -58.209 | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| beam_expansion | width of the wide beam divided by the width of the narrow one |  | 2.2 |  | 0.1 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The surfaces are printed from the wide beam to the narrow one. So the first lens is the positive
  one of zinc selenide.
- The single lenses have calculated focal lengths of 69.53 and -30.06 mm. The patent prints 69.72
  and -30.07.
- The expander is not quite afocal as printed. The patent says: with a space of 40.88 instead of
  36.831 it is afocal near the axis, and with 39.1 it has no spherical aberration left.
- Clear apertures, surface by surface: 30, 30.137, 12.682, 13.059.
- The table was read by an AI from the text of the patent and traced before it was taken.
