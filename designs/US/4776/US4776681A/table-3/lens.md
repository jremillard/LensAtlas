# Projection lens for a television tube, 68.2 mm, F/1

- lens: US4776681A/table-3
- source: US4776681A
- example: Table III, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 68.2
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

- Object at a distance of 764.77 from surface 1.
- Stop: 3.55 behind surface 3, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.258 | 7 | 1.492 / 57.1 | asphere |
| 2 | 87.397 | 17.309 | air | asphere |
| 3 | 81.03 | 17.75 | 1.589 / 61.3 |  |
| 4 | -93.225 | 25.336 | air |  |
| 5 | -333.243 | 8 | 1.492 / 57.1 | asphere |
| 6 | -89.717 | 21.559 | air | asphere |
| 7 | -38.754 | 3 | 1.492 / 57.1 |  |
| 8 | -42 | 1.94 | 1.439 / 50.0 | cooling liquid |
| 9 | infinity | 12.7 | 1.540 / 50.0 | glass of the tube |
| 10 | -500 | 0 | air | asphere |

Materials are index / Abbe number. 1.491 / 57.2 and 1.492 / 57.1 are acrylic.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.278E-06 | -2.437E-09 | -3.189E-13 | 4.675E-16 | 4.145E-19 | -2.057E-22 |
| 2 | 0 | -1.06E-06 | -2.003E-09 | -1.9E-13 | 6.56E-16 | 3.323E-19 | -1.829E-22 |
| 5 | 0 | 8.704E-07 | -3.163E-09 | 6.699E-13 | 6.784E-16 | 3.451E-19 | -3.479E-22 |
| 6 | 0 | 2.129E-06 | -1.18E-09 | -1.835E-12 | 1.491E-15 | 9.406E-19 | -6.336E-22 |
| 10 | 0 | -1.233E-06 | 5.939E-10 | -9.726E-14 | 4.616E-18 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 68.2 | mm | 0.95 | printed | Table III |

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
