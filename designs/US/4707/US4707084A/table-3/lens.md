# Projection lens for a television tube, 67.85 mm, F/1.12

- lens: US4707084A/table-3
- source: US4707084A
- example: Table III, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 67.85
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
| 1 | 117.348 | 8.949 | 1.491 / 57.2 | asphere |
| 2 | 222.782 | 41.17 | air |  |
| 3 | 39.868 | 18.411 | 1.491 / 57.2 |  |
| 4 | -6694.091 | 15.673 | air | asphere |
| 5 | 260.93 | 6.679 | 1.658 / 50.9 |  |
| 6 | -106.871 | 18.466 | air |  |
| 7 | -27.668 | 2 | 1.491 / 57.2 | asphere |
| 8 | infinity | 8.834322 | air |  |

Materials are index / Abbe number. 1.491 / 57.2 and 1.492 / 57.1 are acrylic.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.01 | -6.69E-07 | 2.24E-10 | -1.22E-13 | 2.21E-17 |
| 4 | 0.01 | 1.49E-06 | 1.45E-09 | -1.03E-12 | 6.35E-16 |
| 7 | 0.01 | -6.44E-06 | 2.79E-08 | -5.91E-11 | 5.09E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 67.85 | mm | 0.81 | printed | Table III |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K is the usual conic constant; D, E, F, G, H and I of the patent belong to r to the power 4, 6, 8,
  10, 12 and 14.
- Object: the table is printed for a distant object, so it is at infinity here. In use the screen is
  a few meters or less away, and there is cooling liquid and the glass of the tube before the
  picture; neither is in the table. So the last thickness is only the paraxial focus.
- The focal length comes out 0.8 % from the printed one. The indices are for the d line; the tube of
  a television projector is usually green, where they are a little higher.
- The table was read by an AI from the text of the patent and traced before it was taken.
