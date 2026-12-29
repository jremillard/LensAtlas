# Projection lens for a television tube, 72.881 mm, F/1.12

- lens: US4707084A/table-7
- source: US4707084A
- example: Table VII, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 72.881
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
| 1 | 185.971 | 8.949 | 1.491 / 57.2 |  |
| 2 | 115.96 | 28.666 | air | asphere |
| 3 | 53.594 | 21.61 | 1.491 / 57.2 | asphere |
| 4 | -198.472 | 18.107 | air |  |
| 5 | 180.049 | 14.058 | 1.491 / 57.2 | asphere |
| 6 | -89.499 | 30.417 | air |  |
| 7 | -38.732 | 2 | 1.491 / 57.2 | asphere |
| 8 | infinity | 9.122694 | air |  |

Materials are index / Abbe number. 1.491 / 57.2 and 1.492 / 57.1 are acrylic.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 4.86E-07 | -5.81E-12 | 7.65E-14 | -8.09E-19 |
| 3 | -1 | -1.3E-07 | -1.55E-10 | -3.63E-14 | -1.13E-17 |
| 5 | 0.01 | -3.21E-08 | -2.68E-10 | 4.07E-13 | -1.23E-16 |
| 7 | 0.01 | -5.64E-06 | 2.45E-09 | -3.7E-12 | 4.55E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 72.881 | mm | 0.87 | printed | Table VII |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K is the usual conic constant; D, E, F, G, H and I of the patent belong to r to the power 4, 6, 8,
  10, 12 and 14.
- Surface 2: the patent prints D = 0.486E-16. Only 0.486E-06 brings the light on the axis together
  (3 instead of 400 wavelengths), so the exponent is a misprint.
- Object: the table is printed for a distant object, so it is at infinity here. In use the screen is
  a few meters or less away, and there is cooling liquid and the glass of the tube before the
  picture; neither is in the table. So the last thickness is only the paraxial focus.
- The focal length agrees with the printed one.
- The table was read by an AI from the text of the patent and traced before it was taken.
