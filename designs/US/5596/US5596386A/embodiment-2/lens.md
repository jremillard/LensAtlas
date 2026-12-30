# Projection lens of an autofocus unit, two lenses, embodiment 2

- lens: US5596386A/embodiment-2
- source: US5596386A
- example: Embodiment 2, in text.md
- type: projection
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.994
- numerical_aperture: 0.3917
- wavelength_um: 0.5876
- reading: AI

## Description

A lens of an autofocus unit by Olympus. It projects the light of a diode as a spot onto the object,
and a second lens beside it finds the direction of the spot. This one has two lenses.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index as the patent prints it. The line is not told.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 7.829.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.89259 | 4.6 | 1.51633 | asphere |
| 2 | -82.50735 | 7.354679 | air | asphere |
| 3 | 3.75341 | 2.559259 | 1.51633 |  |
| 4 | 5.44212 | 0.999916 | air |  |

The number in the material column is the index.

| surface | K | A4 |
|---|---|---|
| 1 | -0.617535 | -7.22026E-05 |
| 2 | -73.395359 | -7.34719E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.994 | mm | 0.04 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens is listed from the object, as in the patent. The light goes the other way, from the diode
  at the image plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
