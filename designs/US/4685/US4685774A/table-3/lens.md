# Projection lens for a television tube, 78.7 mm, F/1

- lens: US4685774A/table-3
- source: US4685774A
- example: Table III, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 78.7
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
- Half field: 36 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.255 | 8 | 1.491 / 57.2 | asphere |
| 2 | 191.051 | 31.649 | air | asphere |
| 3 | 77.116 | 19 | 1.491 / 75.2 | asphere |
| 4 | -82.903 | 40.248 | air | asphere |
| 5 | -36.972 | 2 | 1.491 / 57.2 | asphere |
| 6 | infinity | 7.354697 | air |  |

Materials are index / Abbe number. 1.491 / 57.2 and 1.492 / 57.1 are acrylic.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.104E-07 | -4.117E-10 | 2.031E-14 | 5.341E-17 | 1.742E-20 | -1.7E-22 |
| 2 | 0 | 2.855E-07 | -1.463E-11 | 1.566E-13 | 5.37E-17 | -1.997E-19 | -5.61E-23 |
| 3 | -1 | 4.013E-07 | -8.469E-11 | 3.911E-13 | -2.213E-17 | -1.322E-19 | 5.739E-23 |
| 4 | -1 | 3.167E-07 | -2.928E-10 | 4.604E-13 | 1.383E-17 | -2.322E-19 | 9.63E-23 |
| 5 | 0.01 | -2.972E-06 | 2.339E-09 | -1.192E-12 | 2.717E-15 | -4.724E-18 | 2.666E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 78.7 | mm | 0.94 | printed | Table III |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K is the usual conic constant; D, E, F, G, H and I of the patent belong to r to the power 4, 6, 8,
  10, 12 and 14.
- K: the patent prints -.01 or -1.0 without a clear column. With K = -1 for both sides of the strong
  lens (surfaces 3 and 4) and about 0 for the others, the best fitting spheres of Table IIIa come
  out, and the light on the axis comes together.
- Object: the table is printed for a distant object, so it is at infinity here. In use the screen is
  a few meters or less away, and there is cooling liquid and the glass of the tube before the
  picture; neither is in the table. So the last thickness is only the paraxial focus.
- The focal length comes out 0.8 % from the printed one. The indices are for the d line; the tube of
  a television projector is usually green, where they are a little higher.
- Aperture: F/1 would need a beam a little wider than the clear aperture of surface 1, which Table
  IIIa gives as 74.4 mm. The outermost rays of the full aperture go astray; up to about 95 % of it
  the light meets well.
- The table was read by an AI from the text of the patent and traced before it was taken.
