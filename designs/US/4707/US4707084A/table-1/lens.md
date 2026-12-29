# Projection lens for a television tube, 73.24 mm, F/1.12

- lens: US4707084A/table-1
- source: US4707084A
- example: Table I, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 73.24
- f_number: 1.12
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
| 1 | 115.05 | 8.949 | 1.491 / 57.2 | asphere |
| 2 | 183.743 | 31.946 | air |  |
| 3 | 45.82 | 21.028 | 1.491 / 57.2 |  |
| 4 | -525.725 | 13.865 | air | asphere |
| 5 | 441.896 | 10.922 | 1.491 / 57.2 | asphere |
| 6 | -81.69 | 22.318 | air |  |
| 7 | -30.78 | 2 | 1.491 / 57.2 |  |
| 8 | infinity | 8.935696 | air | asphere |

Materials are index / Abbe number. 1.491 / 57.2 and 1.492 / 57.1 are acrylic.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -6.14E-07 | 1.54E-10 | -1.18E-13 | 2.64E-17 |
| 4 | 0.01 | 1E-06 | 9.29E-10 | -5.53E-13 | 2.55E-16 |
| 5 | 0.01 | -2.75E-07 | -1.46E-10 | -8.14E-14 | 6.55E-17 |
| 8 | 0.01 | -2.57E-06 | 7.85E-09 | -1.49E-11 | 1.12E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 73.24 | mm | 0.88 | printed | Table I |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K is the usual conic constant; D, E, F, G, H and I of the patent belong to r to the power 4, 6, 8,
  10, 12 and 14.
- Object: the table is printed for a distant object, so it is at infinity here. In use the screen is
  a few meters or less away, and there is cooling liquid and the glass of the tube before the
  picture; neither is in the table. So the last thickness is only the paraxial focus.
- The focal length agrees with the printed one.
- The table was read by an AI from the text of the patent and traced before it was taken.
