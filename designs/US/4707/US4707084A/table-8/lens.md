# Projection lens for a television tube, 77.905 mm, F/1.13

- lens: US4707084A/table-8
- source: US4707084A
- example: Table VIII, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 77.905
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
| 1 | -1125.147 | 6.243 | 1.491 / 57.2 |  |
| 2 | 241.451 | 28.374 | air | asphere |
| 3 | 57.144 | 22.655 | 1.491 / 57.2 | asphere |
| 4 | -738.941 | 14.932 | air | asphere |
| 5 | 358.66 | 18.726 | 1.613 / 58.6 |  |
| 6 | -90.673 | 46.54 | air |  |
| 7 | -42.831 | 2 | 1.491 / 57.2 | asphere |
| 8 | infinity | 7.030564 | air |  |

Materials are index / Abbe number. 1.491 / 57.2 and 1.492 / 57.1 are acrylic.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.01 | 3.61E-07 | -9.96E-11 | 6.12E-14 | -5.98E-18 |
| 3 | -1 | 2.6E-07 | 4.62E-11 | 1.28E-13 | -6.85E-17 |
| 4 | 0.01 | 8.94E-07 | 3.32E-10 | 4.58E-14 | -5.42E-17 |
| 7 | -1 | -7.08E-06 | 5.52E-09 | -5.52E-12 | 1.36E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 77.905 | mm | 0.93 | printed | Table VIII |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K is the usual conic constant; D, E, F, G, H and I of the patent belong to r to the power 4, 6, 8,
  10, 12 and 14.
- Surface 2: the patent prints D = 0.361E-01 and F = 0.612E-10, which is impossible for a lens of
  this size. With D = 0.361E-06 and F = 0.612E-13 the light on the axis meets within about half a
  wavelength, so these exponents are taken.
- Object: the table is printed for a distant object, so it is at infinity here. In use the screen is
  a few meters or less away, and there is cooling liquid and the glass of the tube before the
  picture; neither is in the table. So the last thickness is only the paraxial focus.
- The focal length comes out 0.7 % from the printed one. The indices are for the d line; the tube of
  a television projector is usually green, where they are a little higher.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.4 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
