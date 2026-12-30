# Zoom viewfinder, 0.41 to 1.1 times

- lens: US6088156A/embodiment-13
- source: US6088156A
- example: Thirteenth embodiment, in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- half_field_deg: 24.94
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder for a compact camera, by Olympus. Two front lenses, of which the second moves for
close objects, two zoom lenses and a field lens. A real image is made inside, turned upright by
prisms and seen through an eyepiece. The prisms are given as plane or curved blocks of glass.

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

| position | half field (deg) | d2 | d4 | d6 | d8 |
|---|---|---|---|---|---|
| 1 | 24.94 | 3.943 | 12.527 | 6.581 | 20.164 |
| 2 | 9.58 | 3.943 | 1.5 | 1.2 | 36.572 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.765 | 3.02 | 1.58423/30.49 |  |
| 2 | 11.271 | d2 | air | asphere |
| 3 | 44.383 | 1 | 1.58423/30.49 |  |
| 4 | 14.631 | d4 | air | asphere |
| 5 | -6.84 | 1.01 | 1.58423/30.49 | asphere |
| 6 | -14.132 | d6 | air |  |
| 7 | 15.267 | 2.69 | 1.49241/57.66 |  |
| 8 | -9.857 | d8 | air | asphere |
| 9 | 14.023 | 3 | 1.49241/57.66 |  |
| 10 | infinity | 2 | air |  |
| 11 | infinity | 39.5 | 1.49241/57.66 |  |
| 12 | -60 | 1 | air |  |
| 13 | 24.248 | 2.5 | 1.49241/57.66 | asphere |
| 14 | -63.12 | 13.5 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 9.5543E-06 | -2.1601E-06 | 2.3038E-08 |
| 4 | 0 | 9.5543E-06 | 9.5543E-06 | -2.1601E-07 |
| 5 | 0 | 3.396E-04 | -3.8876E-05 | 4.7875E-06 |
| 8 | 0 | 4.3448E-04 | -2.839E-06 | -1.5265E-07 |
| 13 | 0 | 5.7843E-05 | -4.7032E-06 | 7.908E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 (wide) | 0.41 |  | 0.028 | printed | Thirteenth embodiment, text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 (tele) | 1.1 |  | 0.01 | printed | Thirteenth embodiment, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.435, 1.109 in the positions 1 to 2; the
  light reaches the eye with -0.50, -0.50 diopters (minus: spreading).
- The printed magnifications are a few percent below the ones from the paraxial calculation, at both
  zoom positions. For the edge of the field, real rays come closer to them.
- Misprint corrected: G (A8) of surface 4 is printed as -2.1601E-6. With it, no light gets through
  the edge of the field at the wide position. With -2.1601E-7 the picture is sharp in both
  positions, and no other single change does that. The terms of this surface look like the ones of
  surface 2, moved by one column.
- Spaces for an object at 1 m: position 1: d2 2.943, d4 13.527, d6 6.581, d8 20.164, printed
  magnification 0.404; position 2: d2 2.943, d4 2.5, d6 1.2, d8 36.572, printed magnification 1.083.
- The table was read by an AI from the text of the patent and traced before it was taken.
