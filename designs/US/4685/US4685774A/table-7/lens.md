# Projection lens for a television tube, 78.27 mm, F/1

- lens: US4685774A/table-7
- source: US4685774A
- example: Table VII, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 78.27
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

- Object at a distance of 1397.9 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.859 | 8 | 1.491 / 57.2 | asphere |
| 2 | 126.597 | 20.019 | air | asphere |
| 3 | 104.999 | 29 | 1.491 / 57.2 | asphere |
| 4 | -62.298 | 40.731 | air | asphere |
| 5 | -38.32 | 5 | 1.586 / 34.0 | asphere |
| 6 | -44.605 | 3 | air |  |
| 7 | -42 | 6 | 1.526 / 60.03 |  |
| 8 | -48 | 7 | 1.460 / 50.0 | cooling liquid |
| 9 | infinity | 0 | air |  |

Materials are index / Abbe number. 1.491 / 57.2 and 1.492 / 57.1 are acrylic.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.394E-07 | -7.509E-10 | 2.98E-13 | 2.197E-17 | -9.188E-20 | -5.645E-23 |
| 2 | 0 | 5.062E-07 | -1.028E-10 | 2.579E-13 | 2.388E-16 | -6.914E-20 | -4.258E-23 |
| 3 | -1 | -4.653E-07 | 7.778E-11 | 5.899E-14 | 3.768E-18 | -2.063E-21 | 1.237E-24 |
| 4 | -1 | -3.364E-07 | -1.158E-10 | -5.415E-14 | 9.965E-18 | 1.264E-20 | -6.475E-26 |
| 5 | 0.01 | 1.58E-06 | -1.122E-09 | -8.019E-13 | 5.435E-16 | 5.326E-19 | -4.744E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 78.27 | mm | 0.94 | printed | Table VII |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K is the usual conic constant; D, E, F, G, H and I of the patent belong to r to the power 4, 6, 8,
  10, 12 and 14.
- K: the patent prints -.01 or -1.0 without a clear column. With K = -1 for both sides of the strong
  lens (surfaces 3 and 4) and about 0 for the others, the best fitting spheres of Table VIIa come
  out, and the light on the axis comes together.
- Object: the distance of the screen is not printed. It is chosen so that the paraxial image lies on
  the last surface, where the phosphor of the tube is.
- The focal length comes out 0.9 % from the printed one. The indices are for the d line; the tube of
  a television projector is usually green, where they are a little higher.
- Aperture: F/1 would need a beam a little wider than the clear aperture of surface 1, which Table
  VIIa gives as 76 mm. The outermost rays of the full aperture go astray; up to about 95 % of it the
  light meets well.
- The table was read by an AI from the text of the patent and traced before it was taken.
