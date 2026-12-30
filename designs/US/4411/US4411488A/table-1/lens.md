# Infrared zoom telescope for thermal cameras, 3.1x to 9.7x, six lenses

- lens: US4411488A/table-1
- source: US4411488A
- example: Table 1, in text.md
- type: infrared telescope
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 10.0
- reading: AI

## Description

A zoom telescope that is put in front of a thermal camera with a scanner. Two parts move: one lens
near the intermediate image, and a pair of lenses in front of it. The pupil for the camera keeps its
size at all magnifications. Six lenses, five of germanium and one of chalcogenide glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive indices are at 10 um and 20 degrees C, from the sister patent US4479695A of the same
  company: germanium 4.00322, BS1 (a chalcogenide glass) 2.49158. This patent does not print them.

## System

- Object at infinity.
- Stop: 33.29 behind surface 12, as printed in the patent. It is the exit pupil.
- Aperture: see the table.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | angular magnification | d2 | d6 | d8 | entrance pupil diameter | half field (deg) |
|---|---|---|---|---|---|---|
| 1 | 3.1 | 30.6 | 240.46 | 66 | 47.43 | 7.87 |
| 2 | 7 | 108.12 | 193.53 | 35.42 | 107.1 | 3.5 |
| 3 | 9.7 | 109.86 | 210.27 | 16.93 | 148.4 | 2.53 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 249.09 | 16 | 4.00322 | germanium |
| 2 | 334.75 | d2 | air |  |
| 3 | -843.67 | 15.3 | 2.49158 | chalcogenide glass BS1 |
| 4 | -1301.07 | 0.5 | air |  |
| 5 | 82.25 | 8 | 4.00322 | germanium |
| 6 | 72.3 | d6 | air |  |
| 7 | 79.6 | 10.02 | 4.00322 | germanium |
| 8 | 117.96 | d8 | air |  |
| 9 | -45.97 | 33.32 | 4.00322 | germanium |
| 10 | -66.72 | 17.5 | air |  |
| 11 | 52 | 5 | 4.00322 | germanium |
| 12 | 64.39 | 33.29 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the exit pupil 33.29 mm behind the last surface | 3.1 |  | 0.25 | printed | column Magnification |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the exit pupil 33.29 mm behind the last surface | 7 |  | 0.15 | printed | column Magnification |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the exit pupil 33.29 mm behind the last surface | 9.7 |  | 0.06 | printed | column Magnification |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- There is no image: the light leaves almost parallel. The patent focuses the telescope on 100 m;
  for an object there the light leaves with 2.39, 2.81, -1.51 dioptres.
- The calculated magnifications are 3.33, 7.14 and 9.68. `gamma_1` is 7 % and `gamma_2` is 2 %
  larger than printed. The sum of the three variable spaces is 337.06 at all positions, so they hold
  no misprint, and no change of one digit elsewhere brings all three magnifications to the printed
  values; the printed ones seem to be rounded design targets.
- The table runs from the exit pupil to the scene. Here it is turned around, so that the light
  enters at surface 1; the signs of the radii are changed.
- The printed field of 46.4 degrees is the full angle at the exit pupil. The half field on the side
  of the scene is calculated with the printed magnification.
- The entrance pupil is the printed magnification times the printed exit pupil of 15.3 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
