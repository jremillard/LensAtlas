# Projection lens for a television tube, 78.46 mm, F/1

- lens: US4685774A/table-4
- source: US4685774A
- example: Table IV, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 78.46
- f_number: 1.0
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens for projection television, by U.S. Precision Lens. It throws the picture of a
bright one-color tube on a screen. A weak front lens with aspheres corrects the errors of the wide
beam, a strong double convex lens does the work, and a negative lens at the tube flattens the field.
The table runs from the screen to the tube.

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
- Half field: 35.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.718 | 7 | 1.491 / 57.2 | asphere |
| 2 | 121.874 | 22.889 | air | asphere |
| 3 | 100.773 | 27 | 1.491 / 57.2 | asphere |
| 4 | -65.053 | 42.766 | air | asphere |
| 5 | -38.67 | 2 | 1.491 / 57.2 | asphere |
| 6 | infinity | 6.869609 | air |  |

Materials are index / Abbe number. 1.491 / 57.2 and 1.492 / 57.1 are acrylic.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -3.228E-07 | -5.975E-10 | 1.621E-13 | -1.125E-17 | -9.129E-20 | -6.032E-23 |
| 2 | 0 | 7.572E-07 | -7.962E-11 | 1.91E-13 | 1.329E-16 | -1.08E-19 | -2.983E-23 |
| 3 | -1 | -4.326E-07 | 6.723E-11 | 4.057E-14 | -1.047E-18 | -3.139E-21 | 4.742E-24 |
| 4 | -1 | -3.014E-07 | -5.533E-11 | -7.621E-14 | 7.864E-18 | 1.77E-20 | 7.948E-27 |
| 5 | 0.01 | -2.796E-06 | 2.3E-09 | -9.769E-13 | 2.174E-15 | -3.218E-18 | 1.639E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 78.46 | mm | 0.94 | printed | Table IV |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K is the usual conic constant; D, E, F, G, H and I of the patent belong to r to the power 4, 6, 8,
  10, 12 and 14.
- K: the patent prints -.01 or -1.0 without a clear column. With K = -1 for both sides of the strong
  lens (surfaces 3 and 4) and about 0 for the others, the best fitting spheres of Table IVa come
  out, and the light on the axis comes together.
- Object: the table is printed for a distant object, so it is at infinity here. In use the screen is
  a few meters or less away, and there is cooling liquid and the glass of the tube before the
  picture; neither is in the table. So the last thickness is only the paraxial focus.
- The focal length comes out 0.8 % from the printed one. The indices are for the d line; the tube of
  a television projector is usually green, where they are a little higher.
- Aperture: F/1 would need a beam a little wider than the clear aperture of surface 1, which Table
  IVa gives as 77 mm. The outermost rays of the full aperture go astray; up to about 95 % of it the
  light meets well.
- The table was read by an AI from the text of the patent and traced before it was taken.
