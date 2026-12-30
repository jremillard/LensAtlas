# Infrared telescope for thermal cameras that keeps its focus with temperature, 2.4x, 10 lenses

- lens: US4679891A/example-10
- source: US4679891A
- example: Example X, in text.md
- type: infrared telescope
- elements: 10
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
- Stop: 22.788 behind surface 20, as printed in the patent. It is the exit pupil.
- Entrance pupil diameter: 26.64.
- Half field: 16.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 349.935 | 3.81 | 2.20020 | zinc sulphide |
| 2 | 73.867 | 1.325 | air |  |
| 3 | 51.535 | 7.62 | 2.6002 | chalcogenide glass IRG 100 |
| 4 | -104.278 | 2.54 | air |  |
| 5 | -60.317 | 3.709 | 4.00324 | germanium |
| 6 | 364.654 | 2.54 | air |  |
| 7 | 216.119 | 6.096 | 2.6002 | chalcogenide glass IRG 100 |
| 8 | -85.923 | 55.91 | air |  |
| 9 | 140.269 | 6.35 | 4.00324 | germanium |
| 10 | -403.072 | 2.286 | air |  |
| 11 | -137.377 | 3.302 | 2.4914 | chalcogenide glass BS1 |
| 12 | 68.572 | 1.139 | air |  |
| 13 | 46.325 | 6.244 | 4.00324 | germanium |
| 14 | 63.984 | 33.595 | air |  |
| 15 | -25.062 | 14.889 | 4.00324 | germanium |
| 16 | -37.247 | 1.016 | air |  |
| 17 | 274.844 | 5.08 | 4.00324 | germanium |
| 18 | -761.14 | 1.016 | air |  |
| 19 | 35.374 | 5.08 | 4.00324 | germanium |
| 20 | 39.599 | 22.788 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the exit pupil 22.788 mm behind the last surface | 2.4 |  | 0.02 | printed | text, "Example X provides a x 2.4 magnification" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- There is no image: the light leaves parallel, the calculated convergence is 0.05 dioptres, and the
  calculated magnification is 2.40.
- The printed field of 72 degrees is the full angle at the exit pupil. The half field on the side of
  the scene is calculated with the magnification.
- The entrance pupil is the magnification times the printed exit pupil of 11.1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
