# Relay lens for an eye inspection device, 1x, telecentric on both sides

- lens: US12616367B2/example-2
- source: US12616367B2
- example: Numerical Example 2, Fig. 7, in text.md
- type: relay lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1.0
- wavelength_um: 0.5876
- reading: AI

## Description

A relay lens of two cemented doublets by Canon, which carries the picture on a diffusing screen to
an image sensor at its own size, from the patent "Optical system and inspection apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.56 nm).

## System

- Object at a distance of 12 from surface 1.
- Stop: surface 4.
- Aperture: not given in the text.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.832 | 4 | 1.562 |  |
| 2 | -6.017 | 1 | 1.792 |  |
| 3 | -13.237 | 11.18 | air |  |
| 4 | infinity | 11.18 | air | aperture stop |
| 5 | 13.656 | 1 | 1.792 |  |
| 6 | 6.065 | 4 | 1.562 |  |
| 7 | -9.594 | 12 | air |  |

Materials are given by index; the Abbe numbers are 56.36 for 1.562 and 40.93 for 1.792.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | lateral magnification |  | -1 |  | 0.001 | printed | text, "same size (1x magnification)" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The paraxial image lies 12.35 behind the last surface, 0.35 behind the printed plane.
- The numerical examples 1, 3 and 4 of the patent are projectors with a cone-shaped lens surface;
  this catalog has no form for a cone, so they are left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
