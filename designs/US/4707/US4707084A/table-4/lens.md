# Projection lens for a television tube, 84.99 mm, F/1.1

- lens: US4707084A/table-4
- source: US4707084A
- example: Table IV, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 84.99
- f_number: 1.1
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
| 1 | 95.282 | 11.21 | 1.491 / 57.2 | asphere |
| 2 | 149.554 | 46.218 | air |  |
| 3 | 53.438 | 24.381 | 1.491 / 57.2 |  |
| 4 | 559.853 | 19.172 | air | asphere |
| 5 | 339.239 | 9.087 | 1.658 / 50.9 |  |
| 6 | -124.636 | 29.819 | air |  |
| 7 | -38.499 | 2 | 1.491 / 57.2 | asphere |
| 8 | infinity | 5.953499 | air |  |

Materials are index / Abbe number. 1.491 / 57.2 and 1.492 / 57.1 are acrylic.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.01 | -1.9E-07 | 1.97E-11 | -2.32E-14 | 3.81E-18 |
| 4 | 0.01 | 9.86E-07 | 4.14E-10 | -2.06E-13 | 9.29E-17 |
| 7 | 0.01 | -2.19E-06 | 5.54E-09 | -5.63E-12 | 2.21E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 84.99 | mm | 1.02 | printed | Table IV |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K is the usual conic constant; D, E, F, G, H and I of the patent belong to r to the power 4, 6, 8,
  10, 12 and 14.
- Surface 1: the patent prints D = -0.190E-16. The same lens in US4697892A (Table XIV) has
  -0.190E-06, and only with this the light on the axis comes together (3 instead of 87 wavelengths).
- Object: the table is printed for a distant object, so it is at infinity here. In use the screen is
  a few meters or less away, and there is cooling liquid and the glass of the tube before the
  picture; neither is in the table. So the last thickness is only the paraxial focus.
- The focal length agrees with the printed one.
- The table was read by an AI from the text of the patent and traced before it was taken.
