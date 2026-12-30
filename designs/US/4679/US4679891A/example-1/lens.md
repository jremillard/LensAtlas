# Infrared telescope for thermal cameras that keeps its focus with temperature, 4.5x, 6 lenses

- lens: US4679891A/example-1
- source: US4679891A
- example: Example I, in text.md
- type: infrared telescope
- elements: 6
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
- Stop: 24.13 behind surface 12, as printed in the patent. It is the exit pupil.
- Entrance pupil diameter: 31.95.
- Half field: 3.41 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.653 | 9.121 | 2.40655 | zinc selenide |
| 2 | -108.661 | 0.576 | air |  |
| 3 | -98.131 | 2.058 | 2.20020 | zinc sulphide |
| 4 | 284.044 | 1.473 | air |  |
| 5 | -501.302 | 3.448 | 4.00324 | germanium |
| 6 | 290.989 | 82.206 | air |  |
| 7 | -24.235 | 12.557 | 4.00324 | germanium |
| 8 | -31.568 | 0.811 | air |  |
| 9 | 319.16 | 6.897 | 4.00324 | germanium |
| 10 | -1164.52 | 0.811 | air |  |
| 11 | 29.42 | 6.694 | 4.00324 | germanium |
| 12 | 29.373 | 24.13 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the exit pupil 24.13 mm behind the last surface | 4.5 |  | 0.027 | printed | text, "Example I provides a x 4.5 magnification" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- There is no image: the light leaves parallel, the calculated convergence is 0.12 dioptres, and the
  calculated magnification is 4.51.
- The printed field of 30 degrees is the full angle at the exit pupil. The half field on the side of
  the scene is calculated with the magnification.
- The entrance pupil is the magnification times the printed exit pupil of 7.1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
