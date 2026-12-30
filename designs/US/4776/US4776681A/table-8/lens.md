# Projection lens for a television tube, 67.9 mm, F/1

- lens: US4776681A/table-8
- source: US4776681A
- example: Table VIII, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 67.9
- f_number: 1.0
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens for projection television, by U.S. Precision Lens. It throws the picture of a
bright one-color tube on a screen. A weak front lens with aspheres corrects the errors of the wide
beam, a strong double convex lens does the work, and a negative lens at the tube flattens the field.
The table runs from the screen to the tube. A weak bent lens between the strong one and the tube
corrects the light far from the axis.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 742.56 from surface 1.
- Stop: 14 behind surface 3, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.01 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 378.348 | 6.78 | 1.492 / 57.1 | asphere |
| 2 | 1917.85 | 20.844 | air | asphere |
| 3 | 93.352 | 20 | 1.589 / 61.3 |  |
| 4 | -82.485 | 20.866 | air |  |
| 5 | -170.505 | 7.63 | 1.492 / 57.1 | asphere |
| 6 | -69.0192 | 30.164 | air | asphere |
| 7 | -38.787 | 3 | 1.492 / 57.1 |  |
| 8 | -42 | 1.94 | 1.439 / 50.0 | cooling liquid |
| 9 | infinity | 12.7 | 1.540 / 50.0 | glass of the tube |
| 10 | -500 | 0 | air | asphere |

Materials are index / Abbe number. 1.491 / 57.2 and 1.492 / 57.1 are acrylic.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -8.234E-07 | 8.469E-10 | 1.505E-12 | -1.462E-15 | 3.394E-19 | -2.195E-23 |
| 2 | 0 | 5.87E-07 | 2.435E-09 | 4.743E-13 | -9.536E-16 | 8.105E-19 | -3.558E-22 |
| 5 | -1 | 3.655E-07 | 3.202E-09 | -3.679E-13 | 8.428E-16 | -8.797E-19 | 3.881E-22 |
| 6 | -1 | 1.848E-06 | 4.485E-10 | 4.061E-12 | -1.669E-15 | -7.375E-19 | 7.896E-22 |
| 10 | 0 | -1.233E-06 | 5.939E-10 | -9.726E-14 | 4.616E-18 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 67.9 | mm | 0.95 | printed | Table VIII |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K is the usual conic constant; D, E, F, G, H and I of the patent belong to r to the power 4, 6, 8,
  10, 12 and 14.
- Object: the distance of the screen is not printed. It is chosen so that the paraxial image lies on
  the last surface, where the phosphor of the tube is.
- The focal length comes out 0.5 % from the printed one. The indices are for the d line; the tube of
  a television projector is usually green, where they are a little higher.
- The outermost 5 % of the full aperture is not well focused on the axis in some of the lenses of
  this patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
