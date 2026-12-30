# Infrared telescope for thermal cameras with two magnifications, 2.9x state, eight lenses

- lens: US4486069A/table-xiv
- source: US4486069A
- example: Table XIV, in text.md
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
and a narrower parallel beam comes out. It has two magnifications: a holder with three small lenses
is turned into the light for the wide field and out of it for the narrow one. This is the state with
low magnification. All lenses are of germanium.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive indices are at 10 um and 20 degrees C: germanium 4.00322, BS1 (a chalcogenide glass of
  Barr and Stroud) 2.49158.

## System

- Object at infinity.
- Stop: 33.46 behind surface 16, as printed in the patent. It is the exit pupil.
- Entrance pupil diameter: 43.5.
- Half field: 8.41 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 184.85 | 11.35 | 4.00322 | germanium |
| 2 | 269.04 | 48.79 | air |  |
| 3 | 2232.29 | 7.5 | 4.00322 | germanium |
| 4 | 1108.9 | 22.09 | air |  |
| 5 | -121.31 | 4.75 | 4.00322 | germanium |
| 6 | -179.52 | 71.31 | air |  |
| 7 | 41.62 | 4.8 | 4.00322 | germanium |
| 8 | 61.88 | 5.25 | air |  |
| 9 | -594.41 | 3.5 | 4.00322 | germanium |
| 10 | infinity | 44.53 | air |  |
| 11 | -27.57 | 14.7 | 4.00322 | germanium |
| 12 | -38.68 | 1 | air |  |
| 13 | 2087.25 | 4.75 | 4.00322 | germanium |
| 14 | -250.34 | 1 | air |  |
| 15 | 49.49 | 5.25 | 4.00322 | germanium |
| 16 | 60.72 | 33.46 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the exit pupil 33.46 mm behind the last surface | 2.9 |  | 0.12 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- There is no image: the light leaves parallel, the calculated convergence is -0.45 dioptres, and
  the calculated magnification is 2.99.
- The table runs from the exit pupil to the scene. Here it is turned around, so that the light
  enters at surface 1; the signs of the radii are changed.
- The printed field of 46.4 degrees is the full angle at the exit pupil. The half field on the side
  of the scene is calculated with the magnification.
- The entrance pupil is the magnification times the printed exit pupil of 15 mm.
- This is table X with a lens of germanium in place of the one of chalcogenide glass.
- The table was read by an AI from the text of the patent and traced before it was taken.
