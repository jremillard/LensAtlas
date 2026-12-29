# Projection lens for a television tube, 78.26 mm, F/1

- lens: US4685774A/table-6
- source: US4685774A
- example: Table VI, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 78.26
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

- Object at a distance of 823.77 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.25 | 8 | 1.491 / 57.2 | asphere |
| 2 | 126.142 | 19.841 | air | asphere |
| 3 | 106.127 | 29 | 1.491 / 57.2 | asphere |
| 4 | -62.052 | 40.517 | air | asphere |
| 5 | -38.078 | 5 | 1.586 / 34.0 | asphere |
| 6 | -46.433 | 3 | air |  |
| 7 | -44 | 6 | 1.526 / 60.0 |  |
| 8 | -50 | 7 | 1.460 / 50.0 | cooling liquid |
| 9 | infinity | 6 | 1.526 / 60.0 |  |
| 10 | infinity | 0 | air |  |

Materials are index / Abbe number. 1.491 / 57.2 and 1.492 / 57.1 are acrylic.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.275E-07 | -7.562E-10 | 3.016E-13 | 2.747E-17 | -9.126E-20 | -6.548E-23 |
| 2 | 0 | 5.259E-07 | -7.944E-11 | 2.725E-13 | 2.377E-16 | -7.377E-20 | -4.335E-23 |
| 3 | -1 | -4.787E-07 | 8.75E-11 | 6.063E-14 | 2.88E-18 | -2.519E-21 | 1.101E-24 |
| 4 | -1 | -3.346E-07 | -1.26E-10 | -5.56E-14 | 9.904E-18 | 1.253E-20 | -1.543E-25 |
| 5 | 0.01 | 1.236E-06 | -4.714E-10 | -9.912E-13 | 3.271E-16 | 5.399E-19 | -3.744E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 78.26 | mm | 0.94 | printed | Table VI |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K is the usual conic constant; D, E, F, G, H and I of the patent belong to r to the power 4, 6, 8,
  10, 12 and 14.
- K: the patent prints -.01 or -1.0 without a clear column. With K = -1 for both sides of the strong
  lens (surfaces 3 and 4) and about 0 for the others, the best fitting spheres of Table VIa come
  out, and the light on the axis comes together.
- Object: the distance of the screen is not printed. It is chosen so that the paraxial image lies on
  the last surface, where the phosphor of the tube is.
- The focal length comes out 0.8 % from the printed one. The indices are for the d line; the tube of
  a television projector is usually green, where they are a little higher.
- Aperture: F/1 would need a beam a little wider than the clear aperture of surface 1, which Table
  VIa gives as 75.2 mm. The outermost rays of the full aperture go astray; up to about 95 % of it
  the light meets well.
- The table was read by an AI from the text of the patent and traced before it was taken.
