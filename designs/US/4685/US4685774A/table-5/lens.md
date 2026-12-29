# Projection lens for a television tube, 73.46 mm, F/1

- lens: US4685774A/table-5
- source: US4685774A
- example: Table V, in text.md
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

- Object at a distance of 880.06 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.647 | 9 | 1.491 / 57.2 | asphere |
| 2 | 117.896 | 17.002 | air | asphere |
| 3 | 96.13 | 26 | 1.491 / 57.2 | asphere |
| 4 | -61.351 | 35.699 | air | asphere |
| 5 | -42.571 | 2 | 1.491 / 57.2 | asphere |
| 6 | infinity | 8.2 | 1.460 / 50.0 | cooling liquid |
| 7 | infinity | 15.5 | 1.526 / 60.03 |  |
| 8 | -600.001 | 0 | air |  |

Materials are index / Abbe number. 1.491 / 57.2 and 1.492 / 57.1 are acrylic.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.097E-07 | -7.73E-10 | 1.995E-13 | -4.524E-18 | -1.88E-19 | -1.193E-22 |
| 2 | 0 | 8.316E-07 | 1.082E-10 | 2.556E-13 | 2.097E-16 | -1.774E-19 | 1.267E-24 |
| 3 | -1 | -5.667E-07 | 2.059E-10 | 5.796E-14 | -1.304E-17 | -8.578E-21 | 1.444E-23 |
| 4 | -1 | -4.985E-07 | -6.42E-11 | -1.663E-13 | -4.377E-18 | 4.216E-20 | 4.502E-24 |
| 5 | 0.01 | -7.325E-06 | 7.335E-09 | -9.409E-12 | 4.257E-15 | -1.522E-19 | -3.5E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 73.46 | mm | 0.88 | printed | Table V |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K is the usual conic constant; D, E, F, G, H and I of the patent belong to r to the power 4, 6, 8,
  10, 12 and 14.
- K: the patent prints -.01 or -1.0 without a clear column. With K = -1 for both sides of the strong
  lens (surfaces 3 and 4) and about 0 for the others, the best fitting spheres of Table Va come out,
  and the light on the axis comes together.
- Object: the distance of the screen is not printed. It is chosen so that the paraxial image lies on
  the last surface, where the phosphor of the tube is.
- The focal length comes out 0.7 % from the printed one. The indices are for the d line; the tube of
  a television projector is usually green, where they are a little higher.
- Aperture: F/1 would need a beam a little wider than the clear aperture of surface 1, which Table
  Va gives as 71.5 mm. The outermost rays of the full aperture go astray; up to about 95 % of it the
  light meets well.
- The table was read by an AI from the text of the patent and traced before it was taken.
