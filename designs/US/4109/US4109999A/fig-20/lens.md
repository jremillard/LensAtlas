# Projection objective of a slit lamp, 39 mm

- lens: US4109999A/fig-20
- source: US4109999A
- example: Table for FIG. 20, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 39.381
- wavelength_um: 0.5876
- reading: AI

## Description

The objective in the lighting unit of a slit lamp microscope for eye doctors, by Mamiya. It throws
the image of a narrow slit into the eye. The first cemented lens is far from the others.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.16 | 4 | 1.62004 / 36.3 |  |
| 2 | 124.26 | 2 | 1.51823 / 59.0 |  |
| 3 | 18.96 | 144.6 | air |  |
| 4 | -416 | 3 | 1.69895 / 30.1 |  |
| 5 | 476.33 | 6.8 | 1.497 / 81.3 |  |
| 6 | -91 | 0.2 | air |  |
| 7 | 630 | 45 | 1.497 / 81.3 |  |
| 8 | -180 | 0.35 | air |  |
| 9 | 128 | 6.4 | 1.497 / 81.3 |  |
| 10 | -884 | 0.8 | air |  |
| 11 | 72.84 | 7.5 | 1.497 / 81.3 |  |
| 12 | -398.1 | 2.5 | 1.69895 / 30.1 |  |
| 13 | 182.46 | 86.46794 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 39.381 | mm | 0.17 | printed | above the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: the table gives 39.54, 0.41 % more than printed. Rounded indexes such as 1.497
  explain a part of it.
- The patent shows the aberrations for the projection at -0.63 times. The distances for that are not
  printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
