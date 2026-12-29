# Projection lens for a television tube, 84.3 mm, F/1

- lens: US4776681A/table-5
- source: US4776681A
- example: Table V, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 84.3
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

- Object at a distance of 1010.8 from surface 1.
- Stop: 17.76 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.231 | 9 | 1.492 / 57.1 | asphere |
| 2 | 82.012 | 22.198 | air | asphere |
| 3 | 69.47 | 25 | 1.517 / 64.2 |  |
| 4 | -119.732 | 13.51 | air |  |
| 5 | -106.983 | 8 | 1.492 / 57.1 | asphere |
| 6 | -82.691 | 33.514 | air | asphere |
| 7 | -43.339 | 5 | 1.527 / 50.0 | glass of the tube or window |
| 8 | -49.7 | 5 | 1.412 / 50.0 | cooling liquid |
| 9 | infinity | 12.5 | 1.527 / 50.0 | glass of the tube or window |
| 10 | -350 | 0 | air |  |

Materials are index / Abbe number. 1.491 / 57.2 and 1.492 / 57.1 are acrylic.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.012E-07 | -2.904E-11 | -4.217E-13 | -1.305E-16 | 1.782E-20 | 2.575E-23 |
| 2 | 0 | 2.45E-07 | 3.88E-10 | -6.627E-13 | -9.977E-17 | 8.908E-20 | 1.446E-23 |
| 5 | 0.01 | 5.275E-07 | 1.558E-09 | -6.502E-14 | -2.145E-16 | -1.005E-19 | 3.51E-23 |
| 6 | 0 | 1.726E-06 | 1.716E-09 | 1.073E-13 | -8.155E-17 | -6.784E-20 | 8.617E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 84.3 | mm | 1.18 | printed | Table V |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K is the usual conic constant; D, E, F, G, H and I of the patent belong to r to the power 4, 6, 8,
  10, 12 and 14.
- Object: the distance of the screen is not printed. It is chosen so that the paraxial image lies on
  the last surface, where the phosphor of the tube is.
- The focal length comes out 0.4 % from the printed one. The indices are for the d line; the tube of
  a television projector is usually green, where they are a little higher.
- The outermost 5 % of the full aperture is not well focused on the axis in some of the lenses of
  this patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
