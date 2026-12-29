# Projection lens for a television tube, 77.744 mm, F/1.13

- lens: US4707084A/table-6
- source: US4707084A
- example: Table VI, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 77.744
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
| 1 | 864.113 | 6.243 | 1.491 / 57.2 |  |
| 2 | 172.923 | 37.868 | air | asphere |
| 3 | 56.297 | 26.966 | 1.491 / 57.2 | asphere |
| 4 | -400.05 | 11.382 | air | asphere |
| 5 | 187.805 | 16.248 | 1.491 / 57.2 |  |
| 6 | -107.571 | 45.408 | air | asphere |
| 7 | -42.673 | 2 | 1.491 / 57.2 | asphere |
| 8 | infinity | 7.099335 | air |  |

Materials are index / Abbe number. 1.491 / 57.2 and 1.492 / 57.1 are acrylic.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.01 | 4.8E-07 | -1.63E-10 | 1.39E-13 | -2.07E-17 |
| 3 | -1 | 8.94E-08 | 7.05E-12 | 8.57E-15 | -3.18E-17 |
| 4 | 0.01 | 3.14E-07 | 8.71E-11 | -1.36E-13 | 0 |
| 6 | 0 | 1.59E-07 | 2.77E-10 | -7.11E-14 | -9.9E-18 |
| 7 | -1 | -6.87E-06 | 3.95E-09 | -4.06E-12 | 6.38E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 77.744 | mm | 0.93 | printed | Table VI |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K is the usual conic constant; D, E, F, G, H and I of the patent belong to r to the power 4, 6, 8,
  10, 12 and 14.
- The outermost 10 % of the full aperture is not well focused on the axis. K = -1 stands under
  surface 7 in the table and is taken there.
- Object: the table is printed for a distant object, so it is at infinity here. In use the screen is
  a few meters or less away, and there is cooling liquid and the glass of the tube before the
  picture; neither is in the table. So the last thickness is only the paraxial focus.
- The focal length comes out 0.9 % from the printed one. The indices are for the d line; the tube of
  a television projector is usually green, where they are a little higher.
- The table was read by an AI from the text of the patent and traced before it was taken.
