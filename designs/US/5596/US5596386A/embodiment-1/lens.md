# Projection lens of an autofocus unit, a single lens, embodiment 1

- lens: US5596386A/embodiment-1
- source: US5596386A
- example: Embodiment 1, in text.md
- type: projection
- elements: 1
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.992
- numerical_aperture: 0.25
- wavelength_um: 0.5876
- reading: AI

## Description

A lens of an autofocus unit by Olympus. It projects the light of a diode as a spot onto the object,
and a second lens beside it finds the direction of the spot. This one has a single lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index as the patent prints it. The line is not told.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 3.996.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.93429 | 2.2 | 1.51633 |  |
| 2 | -21.38448 | 6.786883 | air |  |

The number in the material column is the index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.992 | mm | 0.032 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens is listed from the object, as in the patent. The light goes the other way, from the diode
  at the image plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
