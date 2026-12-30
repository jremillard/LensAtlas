# Infrared telescope for thermal cameras, 14x, four lenses

- lens: US4397520A/table-1
- source: US4397520A
- example: Table I, in text.md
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
- Stop: 36 behind surface 8, as printed in the patent. It is the exit pupil.
- Entrance pupil diameter: 217.
- Half field: 1.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 303.95 | 18 | 4.00322 | germanium |
| 2 | 452.37 | 116.2 | air |  |
| 3 | 1440.92 | 12.5 | 2.49158 | chalcogenide glass BS1 |
| 4 | 549.66 | 207.56 | air |  |
| 5 | -32.77 | 20.2 | 4.00322 | germanium |
| 6 | -44.96 | 7.6 | air |  |
| 7 | 77.22 | 5.74 | 4.00322 | germanium |
| 8 | 169.06 | 36 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the exit pupil 36 mm behind the last surface | 14 |  | 0.084 | printed | text, "a magnification of X14" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- There is no image: the light leaves parallel, the calculated convergence is -0.37 dioptres, and
  the calculated magnification is 14.01.
- The table runs from the exit pupil to the scene. Here it is turned around, so that the light
  enters at surface 1; the signs of the radii are changed.
- The printed field of 46.3 degrees is the full angle at the exit pupil. The half field on the side
  of the scene is calculated with the magnification.
- The entrance pupil is the magnification times the printed exit pupil of 15.5 mm.
- The patent gives spot sizes for 9.6 um; the main wavelength here is 10 um because the indices are
  known there.
- The table was read by an AI from the text of the patent and traced before it was taken.
