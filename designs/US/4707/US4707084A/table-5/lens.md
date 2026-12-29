# Projection lens for a television tube, 73.25 mm, F/1.12

- lens: US4707084A/table-5
- source: US4707084A
- example: Table V, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 73.25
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
| 1 | 129.775 | 8.949 | 1.491 / 57.2 | asphere |
| 2 | 250.97 | 31.809 | air |  |
| 3 | 53.002 | 20.26 | 1.491 / 57.2 |  |
| 4 | -230.155 | 16.007 | air | asphere |
| 5 | 2920.596 | 9.771 | 1.491 / 57.2 |  |
| 6 | -80.811 | 26.206 | air | asphere |
| 7 | -33.389 | 2 | 1.491 / 57.2 | asphere |
| 8 | -600 | 6.440781 | air |  |

Materials are index / Abbe number. 1.491 / 57.2 and 1.492 / 57.1 are acrylic.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.01 | -6.55E-07 | 9.37E-11 | -7.33E-14 | 1.6E-17 |
| 4 | 0.01 | 7.93E-07 | 4.06E-10 | -2.04E-13 | 9.84E-17 |
| 6 | 0.01 | 3.88E-07 | 2.63E-10 | -6.13E-13 | 2.64E-16 |
| 7 | 0.01 | -1.6E-06 | -8.42E-10 | 2.71E-12 | -1.33E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 73.25 | mm | 0.88 | printed | Table V |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K is the usual conic constant; D, E, F, G, H and I of the patent belong to r to the power 4, 6, 8,
  10, 12 and 14.
- Object: the table is printed for a distant object, so it is at infinity here. In use the screen is
  a few meters or less away, and there is cooling liquid and the glass of the tube before the
  picture; neither is in the table. So the last thickness is only the paraxial focus.
- The focal length comes out -0.4 % from the printed one. The indices are for the d line; the tube
  of a television projector is usually green, where they are a little higher.
- The table was read by an AI from the text of the patent and traced before it was taken.
