# Projection lens for a television tube, 78.18 mm, F/1

- lens: US4776681A/table-10
- source: US4776681A
- example: Table X, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 78.18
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

- Object at a distance of 1223 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -315.328 | 8 | 1.492 / 57.1 | asphere |
| 2 | -169.809 | 35.138 | air | asphere |
| 3 | 70.326 | 19.5 | 1.527 / 50.0 |  |
| 4 | -270.522 | 12.912 | air |  |
| 5 | 236.802 | 9 | 1.492 / 57.1 | asphere |
| 6 | -232.758 | 47.919 | air | asphere |
| 7 | -39.507 | 3.5 | 1.586 / 34.0 | asphere |
| 8 | -42 | 7 | 1.417 / 50.0 | cooling liquid |
| 9 | infinity | 0 | air |  |

Materials are index / Abbe number. 1.491 / 57.2 and 1.492 / 57.1 are acrylic.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.877E-06 | 4.169E-10 | 4.372E-13 | -2.819E-16 | 9.486E-20 | -1.511E-23 |
| 2 | 0 | -1.237E-06 | 7.071E-10 | -2.489E-15 | 1.034E-16 | -7.923E-20 | 1.838E-23 |
| 5 | -1 | 1.231E-06 | 6.586E-10 | 4.893E-13 | 1.141E-17 | -1.471E-19 | 1.252E-22 |
| 6 | -1 | 1.683E-06 | 1.407E-09 | -1.069E-14 | 1.236E-16 | 4.008E-20 | 1.138E-22 |
| 7 | 0.01 | -7.644E-06 | 1.287E-08 | -1.152E-11 | 6.381E-15 | -2.734E-18 | 7.962E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 78.18 | mm | 1.09 | printed | Table X |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K is the usual conic constant; D, E, F, G, H and I of the patent belong to r to the power 4, 6, 8,
  10, 12 and 14.
- Object: the distance of the screen is not printed. It is chosen so that the paraxial image lies on
  the last surface, where the phosphor of the tube is.
- The focal length comes out 0.4 % from the printed one. The indices are for the d line; the tube of
  a television projector is usually green, where they are a little higher.
- The table was read by an AI from the text of the patent and traced before it was taken.
