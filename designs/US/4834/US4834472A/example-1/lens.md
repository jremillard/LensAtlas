# Infrared laser beam expander, 2 elements, 4.3x

- lens: US4834472A/example-1
- source: US4834472A
- example: Example 1 in text.md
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
and one of zinc selenide widen the beam 4.3 times and keep it parallel when the temperature changes.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 10.6 µm: germanium 4.00324, zinc selenide 2.40655. The Abbe number (868 and
  57.9) is the one of the patent for the infrared.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: 20.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.828 | 3.81 | 4.00324 / 868 | element 1 |
| 2 | 40.319 | 90.17 | air |  |
| 3 | -201.739 | 7.62 | 2.40655 / 57.9 | element 2 |
| 4 | -95.476 | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| beam_expansion | width of the wide beam divided by the width of the narrow one |  | 4.3 |  | 0.1 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Light goes from the narrow beam to the wide one.
- The single lenses have calculated focal lengths of -28.82 and 123.68 mm. The patent prints -28.985
  and 125.
- Clear apertures, surface by surface: 20.015, 19.203, 87.867, 88.77.
- The table was read by an AI from the text of the patent and traced before it was taken.
