# Infrared telescope for thermal cameras with two magnifications, 11.5x state, five lenses

- lens: US4486069A/table-i
- source: US4486069A
- example: Table I, in text.md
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
- Stop: 23.86 behind surface 10, as printed in the patent. It is the exit pupil.
- Entrance pupil diameter: 126.5.
- Half field: 2.87 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 184.85 | 11.35 | 4.00322 | germanium |
| 2 | 269.04 | 47.29 | air |  |
| 3 | 1432.15 | 9 | 2.49158 | chalcogenide glass BS1 |
| 4 | 610.07 | 152.11 | air |  |
| 5 | -24.97 | 13.95 | 4.00322 | germanium |
| 6 | -35.65 | 1 | air |  |
| 7 | 482.88 | 5 | 4.00322 | germanium |
| 8 | -344.97 | 1 | air |  |
| 9 | 47.97 | 5.25 | 4.00322 | germanium |
| 10 | 70.13 | 23.86 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the exit pupil 23.86 mm behind the last surface | 11.5 |  | 0.08 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- There is no image: the light leaves parallel, the calculated convergence is -0.27 dioptres, and
  the calculated magnification is 11.50.
- The table runs from the exit pupil to the scene. Here it is turned around, so that the light
  enters at surface 1; the signs of the radii are changed.
- The printed field of 60 degrees is the full angle at the exit pupil. The half field on the side of
  the scene is calculated with the magnification.
- The entrance pupil is the magnification times the printed exit pupil of 11 mm.
- The table leaves out the field angle; the head of table III gives 60 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
