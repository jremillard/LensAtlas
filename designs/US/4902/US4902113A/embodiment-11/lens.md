# Single aspheric objective for optical discs, NA 0.53, embodiment 11

- lens: US4902113A/embodiment-11
- source: US4902113A
- example: Embodiment 11, in text.md
- type: optical disc lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- numerical_aperture: 0.53
- wavelength_um: 0.78
- reading: AI

## Description

A single small lens by Olympus with two aspheric faces for reading and writing optical discs. It
focuses a parallel laser beam through the clear cover of the disc.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 3.71.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.1095 | 1.95 | 1.48638 | asphere |
| 2 | -6.1512 | 1.67 | air | asphere |
| 3 | infinity | 1.2 | 1.553 | disc |
| 4 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -1.2913 | 9.5343E-03 | -2.6221E-05 | -2.1217E-06 |
| 2 | -21.715 | 4.207E-05 | 1.4665E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.5 | mm | 0.006 | printed | table header |
| image | image distance from the back face of the disc |  | 0 | mm | 0.012 | printed | WD in the table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Image: on the back face of the disc plate (thickness 1.2 or 1.25 mm).
- Printed free distance between lens and disc (WD): 1.67 mm.
- In the formula of the patent the number p is 1 plus the conic constant; the conic constants here
  are p minus 1.
- Stop: not given in the text. The front face of the lens is a choice.
- Aperture: twice the focal length times the printed numerical aperture.
- The table was read by an AI from the text of the patent and traced before it was taken.
