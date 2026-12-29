# Projection lens for a television tube, 73.46 mm, F/1

- lens: US4685774A/table-8
- source: US4685774A
- example: Table VIII, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 73.46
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

- Object at a distance of 879.27 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.476 | 9 | 1.491 / 57.2 | asphere |
| 2 | 117.72 | 16.64 | air | asphere |
| 3 | 95.471 | 26 | 1.491 / 57.2 | asphere |
| 4 | -61.646 | 35.75 | air | asphere |
| 5 | -40.48 | 2 | 1.586 / 34.0 | asphere |
| 6 | -45.194 | 8.2 | 1.460 / 50.0 | cooling liquid |
| 7 | infinity | 15.5 | 1.526 / 60.03 |  |
| 8 | -600.001 | 0 | air |  |

Materials are index / Abbe number. 1.491 / 57.2 and 1.492 / 57.1 are acrylic.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.367E-07 | -7.618E-10 | 1.948E-13 | -9.533E-18 | -1.828E-19 | -1.243E-22 |
| 2 | 0 | 8.323E-07 | 1.028E-10 | 2.659E-13 | 2.195E-16 | -1.797E-19 | -7.675E-24 |
| 3 | -1 | -5.358E-07 | 2.188E-10 | 6.487E-14 | -1.189E-17 | -8.486E-21 | 1.435E-23 |
| 4 | -1 | -5.07E-07 | -7.779E-11 | -1.567E-13 | 4.046E-19 | 4.275E-20 | 4.21E-24 |
| 5 | 0.01 | -6.246E-06 | 6.94E-09 | -9.249E-12 | 4.418E-15 | -1.729E-19 | -4.298E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 73.46 | mm | 0.88 | printed | Table VIII |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K is the usual conic constant; D, E, F, G, H and I of the patent belong to r to the power 4, 6, 8,
  10, 12 and 14.
- K: the patent prints -.01 or -1.0 without a clear column. With K = -1 for both sides of the strong
  lens (surfaces 3 and 4) and about 0 for the others, the best fitting spheres of Table VIIIa come
  out, and the light on the axis comes together.
- Object: the distance of the screen is not printed. It is chosen so that the paraxial image lies on
  the last surface, where the phosphor of the tube is.
- The focal length comes out 0.8 % from the printed one. The indices are for the d line; the tube of
  a television projector is usually green, where they are a little higher.
- Aperture: F/1 would need a beam a little wider than the clear aperture of surface 1, which Table
  VIIIa gives as 72 mm. The outermost rays of the full aperture go astray; up to about 95 % of it
  the light meets well.
- The table was read by an AI from the text of the patent and traced before it was taken.
