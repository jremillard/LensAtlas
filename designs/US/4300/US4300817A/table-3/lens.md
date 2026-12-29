# Projection lens for a television tube, 135 mm, F/1.2

- lens: US4300817A/table-3
- source: US4300817A
- example: Table III, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 135.0
- f_number: 1.2
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for projection television, by U.S. Precision Lens. A weak aspheric lens corrects, a strong
biconvex lens does nearly all the work, and a hollow lens in front of the picture tube flattens the
picture. A plate in front of the tube shields its radiation. All is acrylic. The light goes from the
screen to the tube in the table.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2171.1 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 7 | 1.491 / 57.2 |  |
| 2 | -380.24 | 101.52 | air | asphere |
| 3 | 106.37 | 36 | 1.491 / 57.2 |  |
| 4 | -154.53 | 91.66 | air | asphere |
| 5 | -61.31 | 4 | 1.491 / 57.2 | asphere |
| 6 | infinity | 1 | air |  |
| 7 | infinity | 8 | 1.491 / 57.2 | radiation shield |
| 8 | infinity | 5.5 | air |  |

Materials are index / Abbe number. 1.491 / 57.2 is acrylic.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.01 | 1.667E-07 | -3.704E-11 | 1.238E-14 | -1.362E-18 |
| 4 | -1 | 1.425E-07 | 4.427E-12 | -9.792E-16 | 6.111E-20 |
| 5 | -0.01 | 2.362E-08 | -6.453E-11 | -2.695E-14 | 1.78E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 135 | mm | 1.35 | printed | head of Table III |
| image | paraxial image behind the last surface | object at the distance above | 5.5 | mm | 0.05 | printed | distance from S8 to the tube |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the distance of the screen is not printed. It is chosen so that the image lies on the
  printed place of the tube.
- Half field: the patent says 20 to 25 degrees for all these lenses.
- The table was read by an AI from the text of the patent and traced before it was taken.
