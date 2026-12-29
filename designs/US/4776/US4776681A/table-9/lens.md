# Projection lens for a television tube, 78 mm, F/1

- lens: US4776681A/table-9
- source: US4776681A
- example: Table IX, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 78.0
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

- Object at a distance of 1238.1 from surface 1.
- Stop: 30.23 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -671.234 | 8 | 1.492 / 57.1 | asphere |
| 2 | -207.481 | 32.506 | air | asphere |
| 3 | 73.416 | 20 | 1.527 / 56.0 |  |
| 4 | -205.356 | 10.32 | air |  |
| 5 | 497.492 | 9 | 1.492 / 57.1 | asphere |
| 6 | -184.865 | 48.788 | air | asphere |
| 7 | -39.698 | 3.5 | 1.586 / 34.0 | asphere |
| 8 | -42 | 7 | 1.432 / 50.0 | cooling liquid |
| 9 | infinity | 0 | air |  |

Materials are index / Abbe number. 1.491 / 57.2 and 1.492 / 57.1 are acrylic.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.15E-06 | 2.969E-10 | 4.509E-13 | -2.485E-16 | 1.182E-19 | -2.974E-23 |
| 2 | 0 | -1.471E-06 | 6.231E-10 | 3.104E-14 | 1.427E-16 | -7.749E-20 | 1.15E-23 |
| 5 | -1 | 1.369E-06 | 4.434E-10 | 4.55E-13 | 8.954E-17 | -1.127E-19 | 5.257E-23 |
| 6 | -1 | 1.816E-06 | 9.665E-10 | 6.075E-14 | 2.914E-16 | 1.631E-20 | 1.263E-23 |
| 7 | 0.01 | -7.748E-06 | 1.315E-08 | -1.146E-11 | 6.217E-15 | 2.791E-18 | 8.71E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 78 | mm | 1.09 | printed | Table IX |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K is the usual conic constant; D, E, F, G, H and I of the patent belong to r to the power 4, 6, 8,
  10, 12 and 14.
- The patent prints 560.0 for the Abbe number of the second lens. 56.0 is taken.
- Object: the distance of the screen is not printed. It is chosen so that the paraxial image lies on
  the last surface, where the phosphor of the tube is.
- The focal length comes out 0.5 % from the printed one. The indices are for the d line; the tube of
  a television projector is usually green, where they are a little higher.
- The table was read by an AI from the text of the patent and traced before it was taken.
