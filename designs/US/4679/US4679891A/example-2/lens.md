# Infrared telescope for thermal cameras that keeps its focus with temperature, 3x, 7 lenses

- lens: US4679891A/example-2
- source: US4679891A
- example: Example II, in text.md
- type: infrared telescope
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 10.0
- reading: AI

## Description

A telescope that is put in front of a thermal camera with a scanner. Parallel infrared light goes in
and a narrower parallel beam comes out. It stays sharp when the temperature changes: the lens
materials in the front group are chosen so that their changes cancel.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive indices are at 10 um and 20 degrees C, as printed.

## System

- Object at infinity.
- Stop: 23.368 behind surface 14, as printed in the patent. It is the exit pupil.
- Entrance pupil diameter: 31.5.
- Half field: 11.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.969 | 6.248 | 2.40655 | zinc selenide |
| 2 | -86.627 | 0.361 | air |  |
| 3 | -79.287 | 1.905 | 2.20020 | zinc sulphide |
| 4 | 1283.65 | 1.016 | air |  |
| 5 | -724.062 | 2.159 | 4.00324 | germanium |
| 6 | 199.152 | 61.713 | air |  |
| 7 | 35.92 | 4.191 | 4.00324 | germanium |
| 8 | 41.178 | 36.761 | air |  |
| 9 | -16.254 | 8.409 | 4.00324 | germanium |
| 10 | -23.352 | 0.508 | air |  |
| 11 | -649.186 | 4.318 | 4.00324 | germanium |
| 12 | -126.366 | 0.508 | air |  |
| 13 | 34.399 | 4.191 | 4.00324 | germanium |
| 14 | 38.315 | 23.368 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the exit pupil 23.368 mm behind the last surface | 3 |  | 0.02 | printed | text, "Example II provides a x 3 magnification" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- There is no image: the light leaves parallel, the calculated convergence is -0.06 dioptres, and
  the calculated magnification is 3.00.
- The printed field of 64 degrees is the full angle at the exit pupil. The half field on the side of
  the scene is calculated with the magnification.
- The entrance pupil is the magnification times the printed exit pupil of 10.5 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
