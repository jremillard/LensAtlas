# Infrared telescope for thermal cameras that keeps its focus with temperature, 10.9x, 9 lenses

- lens: US4679891A/example-8
- source: US4679891A
- example: Example VIII, in text.md
- type: infrared telescope
- elements: 9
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
- Stop: 23.368 behind surface 18, as printed in the patent. It is the exit pupil.
- Entrance pupil diameter: 121.
- Half field: 3.81 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 142.903 | 21.336 | 2.40655 | zinc selenide |
| 2 | -441.165 | 1.201 | air |  |
| 3 | -375.348 | 4.826 | 2.20020 | zinc sulphide |
| 4 | 547.051 | 2.54 | air |  |
| 5 | 975.581 | 5.08 | 4.00324 | germanium |
| 6 | 389.613 | 152.448 | air |  |
| 7 | 39.274 | 5.08 | 2.40655 | zinc selenide |
| 8 | 188.963 | 1.524 | air |  |
| 9 | 69.497 | 2.295 | 2.20020 | zinc sulphide |
| 10 | 35.675 | 3.81 | air |  |
| 11 | -262.751 | 2.305 | 4.00324 | germanium |
| 12 | 191.661 | 44.553 | air |  |
| 13 | -18.407 | 4.136 | 4.00324 | germanium |
| 14 | -21.208 | 0.508 | air |  |
| 15 | 769.113 | 4.318 | 4.00324 | germanium |
| 16 | -172.364 | 0.508 | air |  |
| 17 | 29.842 | 4.191 | 4.00324 | germanium |
| 18 | 32.222 | 23.368 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the exit pupil 23.368 mm behind the last surface | 10.9 |  | 0.0654 | printed | text, "Example VIII provides a x 10.9 magnification" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- There is no image: the light leaves parallel, the calculated convergence is -0.78 dioptres, and
  the calculated magnification is 10.87.
- The printed field of 72 degrees is the full angle at the exit pupil. The half field on the side of
  the scene is calculated with the magnification.
- The entrance pupil is the magnification times the printed exit pupil of 11.1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
