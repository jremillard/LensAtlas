# Telescope attachment to match the two cameras of a stereo system

- lens: US5764424A/example
- source: US5764424A
- example: Table I in text.md
- type: converter lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4619.9
- wavelength_um: 0.5876
- reading: AI

## Description

Two meniscus lenses in front of a video camera that make its focal length a little longer. The gap
can be adjusted, so that both cameras of a stereo system get exactly the same magnification, for
example for refueling in flight.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at the d line, as printed.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. Entrance pupil diameter 25 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last thickness is 0.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.52 | 7 | 1.517 / 64.2 | front lens |
| 2 | 90 | 10.413 | air |  |
| 3 | 90 | 3 | 1.517 / 64.2 | rear lens |
| 4 | 41.42 | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ratio | radius of surface 2 / surface 3 | claim 3 and table | 1 | 1 | 0.001 | printed | table I in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The attachment has nearly no power of its own. It makes the focal length of the camera lens 1.157
  times longer (calculated).
- The gap (thickness 2) can be set from 8.25 to 12.53 mm; the table has the middle value 10.413.
- The patent counts the surfaces from the camera side by reference signs: r97, r95 (front lens),
  r93, r91 (rear lens).
- The table was read by an AI from the text of the patent and traced before it was taken.
