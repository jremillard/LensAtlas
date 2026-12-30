# Infrared telescope for thermal cameras that keeps its focus with temperature, 2.4x, 8 lenses

- lens: US4679891A/example-9
- source: US4679891A
- example: Example IX, in text.md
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
- Stop: 33.726 behind surface 16, as printed in the patent. It is the exit pupil.
- Entrance pupil diameter: 26.64.
- Half field: 16.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -37.052 | 4.177 | 4.00324 | germanium |
| 2 | -122.208 | 1.436 | air |  |
| 3 | -104.54 | 9.646 | 2.4914 | chalcogenide glass BS1 |
| 4 | -41.704 | 0.928 | air |  |
| 5 | -679.871 | 9.755 | 2.4914 | chalcogenide glass BS1 |
| 6 | -71.207 | 0.928 | air |  |
| 7 | 56.722 | 7.215 | 2.4914 | chalcogenide glass BS1 |
| 8 | 142.122 | 5.252 | air |  |
| 9 | 271.634 | 4.409 | 2.20020 | zinc sulphide |
| 10 | 56.683 | 74.348 | air |  |
| 11 | -44.884 | 10.391 | 2.20020 | zinc sulphide |
| 12 | -115.346 | 4.081 | air |  |
| 13 | -66.847 | 8.792 | 4.00324 | germanium |
| 14 | -50.272 | 5.948 | air |  |
| 15 | 102.652 | 6.967 | 4.00324 | germanium |
| 16 | 433.1 | 33.726 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the exit pupil 33.726 mm behind the last surface | 2.4 |  | 0.02 | printed | text, "Example IX provides a x 2.4 magnification" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- There is no image: the light leaves parallel, the calculated convergence is 0.41 dioptres, and the
  calculated magnification is 2.40.
- The printed field of 72 degrees is the full angle at the exit pupil. The half field on the side of
  the scene is calculated with the magnification.
- The entrance pupil is the magnification times the printed exit pupil of 11.1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
