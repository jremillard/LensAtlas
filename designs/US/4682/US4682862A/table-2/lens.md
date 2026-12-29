# Projection lens for a television tube, 77.924 mm, F/1

- lens: US4682862A/table-2
- source: US4682862A
- example: Table II, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 77.924
- f_number: 1.0
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens for projection television, by U.S. Precision Lens. It throws the picture of a
bright one-color tube on a screen. A weak front lens with aspheres corrects the errors of the wide
beam, a strong double convex lens does the work, and a negative lens at the tube flattens the field.
The table runs from the screen to the tube. A weak bent lens near the strong one corrects the light
far from the axis.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 8.25 behind surface 3, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.46 | 8 | 1.492 / 57.1 |  |
| 2 | 117.428 | 29.197 | air | asphere |
| 3 | -57.367 | 5.5 | 1.492 / 57.1 |  |
| 4 | -88.787 | 0.5 | air | asphere |
| 5 | 54.965 | 24.5 | 1.517 / 64.2 |  |
| 6 | -380.635 | 3.387 | air |  |
| 7 | 132.636 | 10 | 1.492 / 57.1 | asphere |
| 8 | -160.23 | 38.628 | air | asphere |
| 9 | -35.186 | 2 | 1.492 / 57.1 | asphere |
| 10 | infinity | 7.202097 | air |  |

Materials are index / Abbe number. 1.491 / 57.2 and 1.492 / 57.1 are acrylic.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 2.927E-07 | -6.863E-11 | 9.849E-15 | 4.401E-17 | -9.027E-20 | 2.604E-23 |
| 4 | -1 | -1.624E-08 | 1.59E-10 | 1.198E-14 | -9.038E-17 | 7.838E-20 | -2.252E-23 |
| 7 | 0 | 6.845E-08 | -1.19E-10 | 5.78E-14 | 1.194E-17 | -4.058E-20 | -2.035E-23 |
| 8 | 0.01 | 1.314E-06 | 3.353E-10 | -1.95E-13 | 2.161E-16 | -1.36E-20 | -4.671E-23 |
| 9 | 0.01 | -2.348E-06 | 4.829E-09 | -6.467E-12 | 3.178E-15 | 1.046E-18 | -9.57E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 77.924 | mm | 0.94 | printed | Table II |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K is the usual conic constant; D, E, F, G, H and I of the patent belong to r to the power 4, 6, 8,
  10, 12 and 14.
- Object: the table is printed for a distant object, so it is at infinity here. In use the screen is
  a few meters or less away, and there is cooling liquid and the glass of the tube before the
  picture; neither is in the table. So the last thickness is only the paraxial focus.
- The focal length comes out 0.5 % from the printed one. The indices are for the d line; the tube of
  a television projector is usually green, where they are a little higher.
- The table was read by an AI from the text of the patent and traced before it was taken.
