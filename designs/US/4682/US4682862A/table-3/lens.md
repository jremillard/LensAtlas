# Projection lens for a television tube, 77.973 mm, F/1

- lens: US4682862A/table-3
- source: US4682862A
- example: Table III, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 77.973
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
- Stop: 10.5 behind surface 3, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.111 | 8 | 1.492 / 57.1 |  |
| 2 | 128.317 | 31.413 | air | asphere |
| 3 | -56.939 | 7 | 1.492 / 57.1 |  |
| 4 | -71.776 | 0.5 | air | asphere |
| 5 | 53.181 | 21 | 1.517 / 64.2 |  |
| 6 | 1904.008 | 8.25 | air |  |
| 7 | 123.907 | 9 | 1.492 / 57.1 |  |
| 8 | -163.606 | 36.926 | air | asphere |
| 9 | -34.78 | 2 | 1.492 / 57.1 | asphere |
| 10 | infinity | 7.147887 | air |  |

Materials are index / Abbe number. 1.491 / 57.2 and 1.492 / 57.1 are acrylic.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 3.419E-07 | -6.711E-11 | 4.795E-14 | -4.185E-17 |
| 4 | -1 | -1.526E-07 | 2.051E-12 | 8.352E-14 | -3.699E-17 |
| 8 | 0.01 | 9.403E-07 | 6.194E-10 | -2.664E-13 | 1.667E-16 |
| 9 | 0.01 | -3.065E-06 | 6.091E-09 | -6.773E-12 | 3.125E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 77.973 | mm | 0.94 | printed | Table III |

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
