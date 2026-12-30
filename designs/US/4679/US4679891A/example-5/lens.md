# Infrared telescope for thermal cameras that keeps its focus with temperature, 2.04x, 9 lenses

- lens: US4679891A/example-5
- source: US4679891A
- example: Example V, in text.md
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
- Stop: 31.54 behind surface 18, as printed in the patent. It is the exit pupil.
- Entrance pupil diameter: 20.4.
- Half field: 19.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.566 | 2.7 | 2.20020 | zinc sulphide |
| 2 | 40.009 | 2 | air |  |
| 3 | 47.187 | 5.16 | 2.40655 | zinc selenide |
| 4 | -541.393 | 1 | air |  |
| 5 | 122.634 | 3.3 | 4.00324 | germanium |
| 6 | 233.709 | 2 | air |  |
| 7 | -4025.995 | 2.8 | 4.00324 | germanium |
| 8 | 112.692 | 49.52 | air |  |
| 9 | 67.254 | 4.5 | 4.00324 | germanium |
| 10 | 102.641 | 14.93 | air |  |
| 11 | 153.753 | 4.5 | 4.00324 | germanium |
| 12 | -678.437 | 8.62 | air |  |
| 13 | -34.065 | 2.54 | 4.00324 | germanium |
| 14 | -108.308 | 5 | air |  |
| 15 | -38.606 | 14.65 | 4.00324 | germanium |
| 16 | -37.513 | 15.47 | air |  |
| 17 | 96.51 | 5.35 | 4.00324 | germanium |
| 18 | 305.31 | 31.54 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the exit pupil 31.54 mm behind the last surface | 2.04 |  | 0.02 | printed | text, "Example V provides a x 2.04 magnification" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- There is no image: the light leaves parallel, the calculated convergence is -0.01 dioptres, and
  the calculated magnification is 2.04.
- The printed field of 72 degrees is the full angle at the exit pupil. The half field on the side of
  the scene is calculated with the magnification.
- The entrance pupil is the magnification times the printed exit pupil of 10 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
