# Projection lens of an autofocus unit, a lens and two mirrors, embodiment 5

- lens: US5596386A/embodiment-5
- source: US5596386A
- example: Embodiment 5, in text.md
- type: projection
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19.952
- numerical_aperture: 0.2
- wavelength_um: 0.5876
- reading: AI

## Description

A lens of an autofocus unit by Olympus. It projects the light of a diode as a spot onto the object,
and a second lens beside it finds the direction of the spot. This one has a lens and two mirrors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index as the patent prints it. The line is not told.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 7.981.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.66802 | 4.4 | 1.516330 | asphere |
| 2 | -48.63418 | 6 | air | asphere |
| 3 | infinity | 7 | air | mirror |
| 4 | infinity | 4.642407 | air | mirror |

The number in the material column is the index.

| surface | K | A4 |
|---|---|---|
| 1 | -0.765426 | -7.39209E-05 |
| 2 | 58.503617 | 1.8573E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.952 | mm | 0.0798 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Straight drawing: two flat mirrors turn the light by 90 degrees each. In the table they are planes
  in the air.
- The lens is listed from the object, as in the patent. The light goes the other way, from the diode
  at the image plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
