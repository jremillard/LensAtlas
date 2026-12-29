# Projection lens for a television tube, 135 mm, F/1.09

- lens: US4300817A/table-2
- source: US4300817A
- example: Table II, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 135.0
- f_number: 1.09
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

- Object at a distance of 2077.7 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 7 | 1.491 / 57.2 |  |
| 2 | -512.41 | 114.03 | air | asphere |
| 3 | 96.92 | 42 | 1.491 / 57.2 | asphere |
| 4 | -161.68 | 89.43 | air | asphere |
| 5 | -63.84 | 3 | 1.491 / 57.2 | asphere |
| 6 | infinity | 0.1 | air |  |
| 7 | infinity | 12.5 | 1.491 / 57.2 | radiation shield |
| 8 | infinity | 5.5 | air |  |

Materials are index / Abbe number. 1.491 / 57.2 is acrylic.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.3735 | 1.17E-07 | -2.291E-11 | 8.188E-15 | -8.926E-19 |
| 3 | -0.01 | -7.413E-08 | 3.211E-12 | -3.803E-16 | -7.314E-20 |
| 4 | -1.0539 | 1.422E-07 | 1.141E-12 | -1.251E-16 | -1.817E-21 |
| 5 | -1.0312 | -1.517E-06 | 8.428E-10 | -3.809E-13 | 5.421E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 135 | mm | 1.35 | printed | head of Table II |
| image | paraxial image behind the last surface | object at the distance above | 5.5 | mm | 0.05 | printed | distance from S8 to the tube |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the distance of the screen is not printed. It is chosen so that the image lies on the
  printed place of the tube.
- Half field: the patent says 20 to 25 degrees for all these lenses.
- Surface 2: E is printed as -0.2291E-06. That is a misprint of -0.2291E-10: the other tables have
  the exponent -10, and with it the light on the axis meets in one point.
- The table was read by an AI from the text of the patent and traced before it was taken.
