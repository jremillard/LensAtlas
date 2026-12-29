# Projection lens for a television tube, 52.316 mm, F/1

- lens: US4682862A/table-6
- source: US4682862A
- example: Table VI, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 52.316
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

- Object at a distance of 618.72 from surface 1.
- Stop: 2.79 behind surface 5, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.829 | 7 | 1.492 / 57.1 | asphere |
| 2 | 116.974 | 4.477 | air | asphere |
| 3 | -46.309 | 6 | 1.492 / 57.1 | asphere |
| 4 | -75.814 | 0.531 | air | asphere |
| 5 | 49.712 | 13.956 | 1.589 / 61.3 |  |
| 6 | -92.068 | 13.438 | air |  |
| 7 | -152.677 | 7 | 1.492 / 57.1 | asphere |
| 8 | -50.458 | 16.088 | air | asphere |
| 9 | -26.7 | 4 | 1.517 / 64.2 |  |
| 10 | -42.5 | 1.94 | 1.412 / 50.0 | cooling liquid |
| 11 | infinity | 12.7 | 1.527 / 50.0 | glass of the tube or window |
| 12 | -350 | 0 | air |  |

Materials are index / Abbe number. 1.491 / 57.2 and 1.492 / 57.1 are acrylic.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -4.415E-06 | -7.08E-09 | -4.775E-12 | 3.735E-15 | 5.048E-18 | -2.692E-21 |
| 2 | 0 | -6.248E-06 | -7.671E-09 | 2.534E-12 | 6.306E-15 | 1.267E-18 | -5.136E-21 |
| 3 | 0 | 5.296E-06 | -2.697E-10 | -9.926E-13 | -8.221E-16 | 3.187E-19 | 4.292E-22 |
| 4 | -1 | 7.332E-06 | 1.898E-09 | -3.766E-12 | -4.147E-15 | -3.303E-19 | 6.676E-21 |
| 7 | 0 | -3.003E-06 | 5.538E-09 | -2.06E-11 | 1.968E-14 | 6.235E-17 | -6.921E-20 |
| 8 | 0.01 | 6.215E-07 | 4.076E-09 | -1.625E-12 | 2.7E-15 | 1.292E-17 | 6.352E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 52.316 | mm | 0.63 | printed | Table VI |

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
