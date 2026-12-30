# Infrared lens for thermal cameras that keeps its focus with temperature, 50 mm

- lens: US4679891A/example-3
- source: US4679891A
- example: Example III, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 10.0
- reading: AI

## Description

A lens for the far infrared that stays sharp when the temperature changes. Three thin lenses of zinc
selenide, zinc sulphide and germanium stand close together in front, a small germanium lens stands
behind.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive indices are at 10 um and 20 degrees C, as printed.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.333 | 5.334 | 2.40655 | zinc selenide |
| 2 | -119.997 | 0.254 | air |  |
| 3 | -110.612 | 0.965 | 2.20020 | zinc sulphide |
| 4 | 233.421 | 0.381 | air |  |
| 5 | 558.426 | 1.016 | 4.00324 | germanium |
| 6 | 145.333 | 49.125 | air |  |
| 7 | 26.323 | 2.286 | 4.00324 | germanium |
| 8 | 30.835 | 19.119 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance |  | 19.119 | mm | 0.08 | printed | last distance of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is not printed; 50.0 mm is calculated from the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
