# Projection lens for a television tube, 78.74 mm, F/1

- lens: US4685774A/table-9
- source: US4685774A
- example: Table IX, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 78.74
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
- Half field: 36.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.923 | 8 | 1.491 / 57.2 | asphere |
| 2 | 167.5 | 31.649 | air | asphere |
| 3 | 77.213 | 19 | 1.491 / 57.2 | asphere |
| 4 | -82.19 | 41.256 | air | asphere |
| 5 | -37.991 | 2 | 1.491 / 57.2 | asphere |
| 6 | infinity | 7.103514 | air |  |

Materials are index / Abbe number. 1.491 / 57.2 and 1.492 / 57.1 are acrylic.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -4.147E-07 | -3.654E-10 | 3.099E-15 | 3.136E-17 | 3.928E-21 | -1.607E-22 |
| 2 | 0 | 4.57E-07 | -6.796E-12 | 1.413E-13 | 2.399E-17 | -2.066E-19 | -4.91E-23 |
| 3 | -1 | 3.57E-07 | -7.17E-11 | 3.577E-13 | -3.528E-17 | -1.217E-19 | 5.967E-23 |
| 4 | -1 | 3.82E-07 | -3.734E-10 | 4.649E-13 | 2.219E-17 | -2.364E-19 | 1.021E-22 |
| 5 | 0.01 | -2.344E-06 | -8.612E-10 | -1.62E-12 | 3.729E-15 | -3.887E-18 | 1.684E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 78.74 | mm | 0.94 | printed | Table IX |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K is the usual conic constant; D, E, F, G, H and I of the patent belong to r to the power 4, 6, 8,
  10, 12 and 14.
- K: the patent prints -.01 or -1.0 without a clear column. With K = -1 for both sides of the strong
  lens (surfaces 3 and 4) and about 0 for the others, the best fitting spheres of Table IXa come
  out, and the light on the axis comes together.
- Object: the table is printed for a distant object, so it is at infinity here. In use the screen is
  a few meters or less away, and there is cooling liquid and the glass of the tube before the
  picture; neither is in the table. So the last thickness is only the paraxial focus.
- The focal length comes out 0.8 % from the printed one. The indices are for the d line; the tube of
  a television projector is usually green, where they are a little higher.
- Aperture: F/1 would need a beam a little wider than the clear aperture of surface 1, which Table
  IXa gives as 73 mm. The outermost rays of the full aperture go astray; up to about 95 % of it the
  light meets well.
- The table was read by an AI from the text of the patent and traced before it was taken.
