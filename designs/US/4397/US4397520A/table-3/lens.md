# Infrared telescope for thermal cameras, 16x, four lenses

- lens: US4397520A/table-3
- source: US4397520A
- example: Table III, in text.md
- type: infrared telescope
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 10.0
- reading: AI

## Description

A telescope that is put in front of a thermal camera with a scanner. Parallel infrared light goes in
and a narrower parallel beam comes out. Four lenses with spherical surfaces only: three of germanium
and one of chalcogenide glass against color errors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive indices are at 10 um and 20 degrees C: germanium 4.00322, BS1 (a chalcogenide glass of
  Barr and Stroud) 2.49158. They are not printed in this patent; they are those of the sister patent
  US4479695A of the same company.

## System

- Object at infinity.
- Stop: 23.66 behind surface 8, as printed in the patent. It is the exit pupil.
- Entrance pupil diameter: 180.8.
- Half field: 2.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 261.56 | 19.65 | 4.00322 | germanium |
| 2 | 369.82 | 125.11 | air |  |
| 3 | 2921.41 | 16 | 2.49158 | chalcogenide glass BS1 |
| 4 | 549.66 | 167.03 | air |  |
| 5 | -42.57 | 19.86 | 4.00322 | germanium |
| 6 | -49.89 | 1.05 | air |  |
| 7 | 51 | 9.85 | 4.00322 | germanium |
| 8 | 76.99 | 23.66 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the exit pupil 23.66 mm behind the last surface | 16 |  | 0.096 | printed | text, "a magnification of X16" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- There is no image: the light leaves parallel, the calculated convergence is -0.31 dioptres, and
  the calculated magnification is 16.04.
- The table runs from the exit pupil to the scene. Here it is turned around, so that the light
  enters at surface 1; the signs of the radii are changed.
- The printed field of 72 degrees is the full angle at the exit pupil. The half field on the side of
  the scene is calculated with the magnification.
- The entrance pupil is the magnification times the printed exit pupil of 11.3 mm.
- The patent gives spot sizes for 9.6 um; the main wavelength here is 10 um because the indices are
  known there.
- The table was read by an AI from the text of the patent and traced before it was taken.
