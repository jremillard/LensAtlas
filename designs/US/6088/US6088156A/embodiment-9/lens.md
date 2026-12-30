# Zoom viewfinder, 0.47 to 0.78 times

- lens: US6088156A/embodiment-9
- source: US6088156A
- example: Ninth embodiment, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- half_field_deg: 25.03
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder for a compact camera, by Olympus. Negative, positive and positive lens that form
the zoom, and a field lens. A real image is made inside, turned upright by prisms and seen through
an eyepiece. The prisms are given as plane or curved blocks of glass.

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

| position | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 25.03 | 2 | 2.993 | 23.415 |
| 2 | 15.02 | 2 | 1.182 | 36.434 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.112 | 1 | 1.58423/30.49 |  |
| 2 | -87.208 | d2 | air |  |
| 3 | -3.017 | 1 | 1.58423/30.49 | asphere |
| 4 | -7.221 | d4 | air |  |
| 5 | 11.781 | 4.71 | 1.49241/57.66 |  |
| 6 | -6.717 | d6 | air | asphere |
| 7 | 16.469 | 3 | 1.49241/57.66 |  |
| 8 | infinity | 2 | air |  |
| 9 | infinity | 39.5 | 1.49241/57.66 |  |
| 10 | -60 | 1 | air |  |
| 11 | 24.248 | 2.5 | 1.49241/57.66 | asphere |
| 12 | -63.12 | 13.5 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 2.4368E-03 | -6.961E-04 | 1.6897E-04 |
| 6 | 0 | 7.8664E-04 | 2.6525E-06 | 3.4439E-07 |
| 11 | 0 | 5.7843E-05 | -4.7032E-06 | 7.908E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 (wide) | 0.47 |  | 0.006 | printed | Ninth embodiment, text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 (tele) | 0.78 |  | 0.006 | printed | Ninth embodiment, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.473, 0.784 in the positions 1 to 2; the
  light reaches the eye with -0.49, -0.47 diopters (minus: spreading).
- The table for close objects prints D3 = 63.434 at the tele end; 36.434 is meant, the value of the
  row for infinity. The first gap alone changes.
- Spaces for an object at 1 m: position 1: d2 3.5, d4 2.993, d6 23.415, printed magnification 0.448;
  position 2: d2 3.5, d4 1.182, d6 36.434, printed magnification 0.747.
- The table was read by an AI from the text of the patent and traced before it was taken.
