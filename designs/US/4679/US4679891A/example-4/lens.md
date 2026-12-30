# Infrared telescope for thermal cameras that keeps its focus with temperature, 3x, 8 lenses

- lens: US4679891A/example-4
- source: US4679891A
- example: Example IV, in text.md
- type: infrared telescope
- elements: 8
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
- Stop: 23.368 behind surface 16, as printed in the patent. It is the exit pupil.
- Entrance pupil diameter: 33.3.
- Half field: 13.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.432 | 2.077 | 2.20020 | zinc sulphide |
| 2 | 38.06 | 1.206 | air |  |
| 3 | 40.231 | 7.112 | 2.40655 | zinc selenide |
| 4 | 2425.052 | 1.277 | air |  |
| 5 | 470.431 | 2.032 | 4.00324 | germanium |
| 6 | 66.369 | 1.184 | air |  |
| 7 | 80.723 | 4.572 | 4.00324 | germanium |
| 8 | 185.203 | 91.195 | air |  |
| 9 | 50.406 | 6.244 | 4.00324 | germanium |
| 10 | 66.369 | 41.981 | air |  |
| 11 | -17.46 | 8.227 | 4.00324 | germanium |
| 12 | -24.511 | 0.508 | air |  |
| 13 | 156.516 | 4.318 | 4.00324 | germanium |
| 14 | 1486.597 | 0.508 | air |  |
| 15 | 39.733 | 4.191 | 4.00324 | germanium |
| 16 | 45.581 | 23.368 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the exit pupil 23.368 mm behind the last surface | 3 |  | 0.02 | printed | text, "Example IV provides a x 3 magnification" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- There is no image: the light leaves parallel, the calculated convergence is 0.02 dioptres, and the
  calculated magnification is 3.00.
- The printed field of 72 degrees is the full angle at the exit pupil. The half field on the side of
  the scene is calculated with the magnification.
- The entrance pupil is the magnification times the printed exit pupil of 11.1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
