# Infrared telescope for thermal cameras that keeps its focus with temperature, 10x, 8 lenses

- lens: US4679891A/example-6
- source: US4679891A
- example: Example VI, in text.md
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
- Stop: 23.114 behind surface 16, as printed in the patent. It is the exit pupil.
- Entrance pupil diameter: 111.
- Half field: 4.16 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.807 | 8.139 | 4.00324 | germanium |
| 2 | 87.616 | 3.662 | air |  |
| 3 | 93.719 | 15.218 | 2.40655 | zinc selenide |
| 4 | 240.157 | 1 | air |  |
| 5 | 148.182 | 15.734 | 2.40655 | zinc selenide |
| 6 | -6037.556 | 3.21 | air |  |
| 7 | -976.397 | 5.835 | 2.20020 | zinc sulphide |
| 8 | 125.061 | 30.153 | air |  |
| 9 | -145.601 | 5.376 | 4.00324 | germanium |
| 10 | -157.813 | 110.403 | air |  |
| 11 | -16.756 | 6.699 | 4.00324 | germanium |
| 12 | -21.718 | 8.978 | air |  |
| 13 | -114.59 | 9.054 | 4.00324 | germanium |
| 14 | -72.804 | 1 | air |  |
| 15 | 30.907 | 5.588 | 4.00324 | germanium |
| 16 | 33.505 | 23.114 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the exit pupil 23.114 mm behind the last surface | 10 |  | 0.06 | printed | text, "Example VI provides a x 10 magnification" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- There is no image: the light leaves parallel, the calculated convergence is -0.15 dioptres, and
  the calculated magnification is 9.96.
- The printed field of 72 degrees is the full angle at the exit pupil. The half field on the side of
  the scene is calculated with the magnification.
- The entrance pupil is the magnification times the printed exit pupil of 11.1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
