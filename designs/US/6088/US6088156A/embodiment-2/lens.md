# Zoom viewfinder, 0.5 to 1.13 times

- lens: US6088156A/embodiment-2
- source: US6088156A
- example: Second embodiment, in text.md
- type: viewfinder
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 23.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder for a compact camera, by Olympus. The front group is two negative lenses; the
first one moves for close objects. A real image is made inside, turned upright by prisms and seen
through an eyepiece. The prisms are given as plane or curved blocks of glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Half field: see the table.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d8 | d10 |
|---|---|---|---|---|---|
| 1 | 23.2 | 1.064 | 8.562 | 5.573 | 1.322 |
| 2 | 16.3 | 1.064 | 4.294 | 5.093 | 6.07 |
| 3 | 10.5 | 1.064 | 1.864 | 1.469 | 12.124 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 245.378 | 1 | 1.7495/35.3 |  |
| 2 | 35.174 | d2 | air |  |
| 3 | 18.279 | 1 | 1.5842/30.5 |  |
| 4 | 6.306 | d4 | air | asphere |
| 5 | 3.965 | 2.15 | 1.4924/57.7 | asphere |
| 6 | 9.637 | 0.2 | air |  |
| 7 | 4.404 | 1.69 | 1.5842/30.5 |  |
| 8 | 3.215 | d8 | air |  |
| 9 | 6.095 | 1.67 | 1.4924/57.7 | asphere |
| 10 | 20.06 | d10 | air |  |
| 11 | infinity | 12 | 1.4924/57.7 |  |
| 12 | -10 | 0.7 | air |  |
| 13 | infinity | 29 | 1.4924/57.7 |  |
| 14 | infinity | 0.7 | air |  |
| 15 | 17.326 | 2.3 | 1.4924/57.7 | asphere |
| 16 | -24.527 | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | -3.7276E-04 | -6.4862E-05 | 1.9591E-06 |
| 5 | 0 | -1.6325E-03 | -2.7338E-05 | -6.8383E-06 |
| 9 | 0 | -6.9155E-04 | -3.1109E-05 | 6.9023E-07 |
| 15 | 0 | -1.1542E-04 | 3.4242E-06 | -6.9852E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 (wide) | 0.5 |  | 0.0092 | printed | Second embodiment, text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 (middle) | 0.75 |  | 0.0064 | printed | Second embodiment, text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 (tele) | 1.13 |  | 0.006 | printed | Second embodiment, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.508, 0.756, 1.134 in the positions 1 to 3;
  the light reaches the eye with -0.51, -0.52, -0.53 diopters (minus: spreading).
- The printed magnifications are a few percent below the ones from the paraxial calculation, at both
  zoom positions. For the edge of the field, real rays come closer to them.
- For near objects the first lens is also shifted by 4.9 mm and tilted by 10.4 degrees, to follow
  the camera lens beside the finder. Here the finder is centered, as printed for infinity.
- Spaces for an object at 0.6 m: position 1: d2 4.988; position 2: d2 4.988; position 3: d2 4.988.
- The table was read by an AI from the text of the patent and traced before it was taken.
