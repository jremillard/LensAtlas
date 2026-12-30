# Zoom viewfinder, 0.45 to 0.78 times

- lens: US6088156A/embodiment-10
- source: US6088156A
- example: Tenth embodiment, in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- half_field_deg: 25.97
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder for a compact camera, by Olympus. Zoom with a moving front part, an image inside
and a folding prism. A real image is made inside, turned upright by prisms and seen through an
eyepiece. The prisms are given as plane or curved blocks of glass.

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

| position | half field (deg) | d4 | d6 | d8 |
|---|---|---|---|---|
| 1 | 25.97 | 4.268 | 0.71 | 3.849 |
| 2 | 15.26 | 1.2 | 0.71 | 19.878 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.947 | 8 | 1.49241/57.66 | asphere |
| 2 | -7.671 | 0.03 | air |  |
| 3 | 13.455 | 6.48 | 1.49241/57.66 |  |
| 4 | -10.069 | d4 | air | asphere |
| 5 | -9.132 | 1 | 1.58423/30.49 | asphere |
| 6 | 89.015 | d6 | air |  |
| 7 | -47.427 | 1 | 1.58423/30.49 |  |
| 8 | -138.936 | d8 | air |  |
| 9 | 15.281 | 3 | 1.49241/57.66 |  |
| 10 | infinity | 2 | air |  |
| 11 | infinity | 39.5 | 1.49241/57.66 |  |
| 12 | -60 | 1 | air |  |
| 13 | 24.248 | 2.5 | 1.49241/None | asphere |
| 14 | -63.12 | 13.5 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -2.5307E-04 | -4.6956E-05 | -4.1702E-07 |
| 4 | 0 | 3.8932E-04 | -2.5376E-07 | 7.2986E-09 |
| 5 | 0 | 3.1099E-04 | 3.2293E-06 | -2.5062E-08 |
| 13 | 0 | 5.7843E-05 | -4.7032E-06 | 7.908E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 (wide) | 0.45 |  | 0.02 | printed | Tenth embodiment, text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 (tele) | 0.78 |  | 0.025 | printed | Tenth embodiment, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.468, 0.802 in the positions 1 to 2; the
  light reaches the eye with +0.49, +0.49 diopters (minus: spreading).
- The printed magnifications are a few percent below the ones from the paraxial calculation, at both
  zoom positions. For the edge of the field, real rays come closer to them.
- The light comes to the eye slightly converging, in all positions. The other finders of the patent
  let it spread by 0.5 diopters. Kept as printed.
- Spaces for an object at 1 m: position 1: d4 4.268, d6 2.359, d8 2.2, printed magnification 0.446;
  position 2: d4 1.2, d6 2.21, d8 18.378, printed magnification 0.782.
- The table was read by an AI from the text of the patent and traced before it was taken.
