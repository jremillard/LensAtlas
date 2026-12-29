# Projection television lens, 5 lenses, F/1, f = 85.92 mm

- lens: US4792217A/example-12
- source: US4792217A
- example: example 12, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 85.92
- f_number: 1.0
- half_field_deg: 31.5
- magnification: -0.1286
- wavelength_um: 0.5461
- reading: AI

## Description

A lens for a projection television, by Pioneer. It throws the picture of a small, very bright
picture tube onto a large screen; a set has three of them, for red, green and blue. Five lenses. The
third lens, or one of the middle lenses, is of glass and carries most of the power. The others are
plastic with aspheric surfaces, chosen so that warmth does not shift the focus. The table runs from
the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 806.48 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.484 | 7.471 | 1.492 | asphere |
| 2 | 546.304 | 10.706 | air | asphere |
| 3 | -83.215 | 4.45 | 1.492 | asphere |
| 4 | -134.831 | 20.295 | air | asphere |
| 5 | 64.648 | 38.571 | 1.519 |  |
| 6 | -156.679 | 15.265 | air |  |
| 7 | 790.572 | 4.542 | 1.491 | asphere |
| 8 | 1261.573 | 34 | air | asphere |
| 9 | -47.203 | 3.2 | 1.624 |  |
| 10 | infinity | 4.5 | 1.433 | cooling liquid |
| 11 | infinity | 10.3 | 1.542 | tube glass |
| 12 | infinity | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.126 | -8.962E-07 | 3.131E-10 | 2.479E-13 | -8.831E-17 |
| 2 | 0 | -6.308E-07 | 1.688E-09 | -4.467E-13 | 5.42E-17 |
| 3 | 0 | 7.541E-06 | -3.216E-09 | 8.173E-13 | -1.173E-16 |
| 4 | 0 | 7.037E-06 | -4.296E-09 | 1.358E-12 | -2.141E-16 |
| 7 | 0 | -1.887E-06 | -3.089E-09 | 1.007E-12 | 1.71E-16 |
| 8 | 0 | -5.297E-07 | -3.027E-09 | 1.496E-12 | 1.694E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85.92 | mm | 0.344 | printed | example 12 in text.md |
| magnification | magnification |  | -0.1286 |  | 0.000514 | printed | example 12 in text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.33 | printed | example 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the text gives a half angle of view of 31.5 degrees for the invention.
- The distance of the screen is not printed. It is calculated from the printed magnification.
- The paraxial image lies 0.25 mm behind the phosphor.
- The table was read by an AI from the text of the patent and traced before it was taken.
