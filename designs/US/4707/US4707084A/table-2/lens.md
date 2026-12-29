# Projection lens for a television tube, 77.83 mm, F/1.13

- lens: US4707084A/table-2
- source: US4707084A
- example: Table II, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 77.83
- f_number: 1.13
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for projection television, by U.S. Precision Lens. It throws the picture of a bright
one-color tube on a screen. A weak front lens with an asphere corrects the errors of the wide beam,
two positive lenses do the work, and a negative lens at the tube flattens the field. The table runs
from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 698.318 | 5.978 | 1.491 / 57.2 | asphere |
| 2 | 823.548 | 34.213 | air |  |
| 3 | 51.553 | 25.758 | 1.491 / 57.2 |  |
| 4 | -512.74 | 13.04 | air | asphere |
| 5 | 311.806 | 13.61 | 1.491 / 57.2 | asphere |
| 6 | -98.754 | 33.576 | air | asphere |
| 7 | -31.518 | 2 | 1.491 / 57.2 | asphere |
| 8 | infinity | 6.949559 | air |  |

Materials are index / Abbe number. 1.491 / 57.2 and 1.492 / 57.1 are acrylic.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.01 | -5.76E-07 | 1.94E-10 | -9.6E-14 | 1.78E-17 |
| 4 | 0.01 | 1.16E-06 | 4.57E-10 | -1.12E-13 | 1.32E-17 |
| 5 | 0.01 | 7.09E-08 | 1.54E-10 | -4.14E-13 | 9.03E-17 |
| 6 | -1 | 0 | 0 | 0 | 0 |
| 7 | -1 | -4.79E-06 | 1.02E-10 | -7.37E-10 | -5.17E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 77.83 | mm | 0.93 | printed | Table II |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K is the usual conic constant; D, E, F, G, H and I of the patent belong to r to the power 4, 6, 8,
  10, 12 and 14.
- Object: the table is printed for a distant object, so it is at infinity here. In use the screen is
  a few meters or less away, and there is cooling liquid and the glass of the tube before the
  picture; neither is in the table. So the last thickness is only the paraxial focus.
- The focal length comes out 0.9 % from the printed one. The indices are for the d line; the tube of
  a television projector is usually green, where they are a little higher.
- The table was read by an AI from the text of the patent and traced before it was taken.
