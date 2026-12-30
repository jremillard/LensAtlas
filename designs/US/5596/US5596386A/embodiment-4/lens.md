# Projection lens of an autofocus unit, a prism with curved faces and two reflections, embodiment 4

- lens: US5596386A/embodiment-4
- source: US5596386A
- example: Embodiment 4, in text.md
- type: projection
- elements: 3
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
and a second lens beside it finds the direction of the spot. This one has a prism with curved faces
and two reflections.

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
| 1 | 16.58602 | 10 | 1.492410 | asphere |
| 2 | infinity | 10 | 1.492410 | reflecting face of the prism |
| 3 | infinity | 10 | 1.492410 | reflecting face of the prism |
| 4 | -9.71778 | 8.09482 | air | asphere |

The number in the material column is the index.

| surface | K | A4 |
|---|---|---|
| 1 | 0.95379 | -5.0152E-05 |
| 4 | -1.125924 | 2.69181E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.952 | mm | 0.0798 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Straight drawing: the light is turned by 90 degrees at each flat face marked as reflecting. In the
  table they are planes in the glass.
- The lens is listed from the object, as in the patent. The light goes the other way, from the diode
  at the image plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
