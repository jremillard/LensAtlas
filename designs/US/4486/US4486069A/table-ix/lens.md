# Infrared telescope for thermal cameras with two magnifications, 8.6x state, five lenses

- lens: US4486069A/table-ix
- source: US4486069A
- example: Table IX, in text.md
- type: infrared telescope
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 10.0
- reading: AI

## Description

A telescope that is put in front of a thermal camera with a scanner. Parallel infrared light goes in
and a narrower parallel beam comes out. It has two magnifications: a holder with three small lenses
is turned into the light for the wide field and out of it for the narrow one. This is the state with
high magnification. One lens is of chalcogenide glass against color errors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive indices are at 10 um and 20 degrees C: germanium 4.00322, BS1 (a chalcogenide glass of
  Barr and Stroud) 2.49158.

## System

- Object at infinity.
- Stop: 33.46 behind surface 10, as printed in the patent. It is the exit pupil.
- Entrance pupil diameter: 129.
- Half field: 2.85 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 184.85 | 11.35 | 4.00322 | germanium |
| 2 | 269.04 | 47.29 | air |  |
| 3 | 1432.15 | 9 | 2.49158 | chalcogenide glass BS1 |
| 4 | 610.07 | 156.23 | air |  |
| 5 | -27.57 | 14.7 | 4.00322 | germanium |
| 6 | -38.68 | 1 | air |  |
| 7 | 2087.25 | 4.75 | 4.00322 | germanium |
| 8 | -250.34 | 1 | air |  |
| 9 | 49.49 | 5.25 | 4.00322 | germanium |
| 10 | 60.72 | 33.46 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the exit pupil 33.46 mm behind the last surface | 8.6 |  | 0.08 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- There is no image: the light leaves parallel, the calculated convergence is -1.11 dioptres, and
  the calculated magnification is 8.65.
- The table runs from the exit pupil to the scene. Here it is turned around, so that the light
  enters at surface 1; the signs of the radii are changed.
- The printed field of 46.4 degrees is the full angle at the exit pupil. The half field on the side
  of the scene is calculated with the magnification.
- The entrance pupil is the magnification times the printed exit pupil of 15 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
