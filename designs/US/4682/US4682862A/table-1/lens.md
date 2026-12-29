# Projection lens for a television tube, 67.91 mm, F/1

- lens: US4682862A/table-1
- source: US4682862A
- example: Table I, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 67.91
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
- Stop: 18.01 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.645 | 6.2 | 1.492 / 57.1 | asphere |
| 2 | 313.189 | 21.698 | air |  |
| 3 | -95.418 | 6 | 1.492 / 57.1 | asphere |
| 4 | -85.851 | 0.5 | air | asphere |
| 5 | 94.246 | 22.5 | 1.517 / 64.2 |  |
| 6 | -66.661 | 44.437 | air |  |
| 7 | -34.347 | 2 | 1.492 / 57.1 | asphere |
| 8 | infinity | 2.202127 | air |  |

Materials are index / Abbe number. 1.491 / 57.2 and 1.492 / 57.1 are acrylic.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 1.326 | -1.306E-06 | -1.032E-09 | 4.428E-13 | -5.432E-16 | 4.663E-19 | -1.984E-22 |
| 3 | 0.01 | 2.57E-08 | -1.528E-10 | 1.22E-14 | -3.139E-16 | -4.321E-20 | 2.879E-22 |
| 4 | 0.01 | 5.337E-07 | -2.943E-10 | 5.879E-13 | -5.148E-16 | 7.578E-20 | 2.282E-22 |
| 7 | 0.01 | -8.391E-06 | 2.263E-08 | -2.779E-11 | 1.374E-14 | 2.312E-18 | -1.497E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 67.91 | mm | 0.81 | printed | Table I |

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
