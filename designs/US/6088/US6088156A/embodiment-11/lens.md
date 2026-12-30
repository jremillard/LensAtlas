# Zoom viewfinder, 0.38 to 1.02 times

- lens: US6088156A/embodiment-11
- source: US6088156A
- example: Eleventh embodiment, in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- half_field_deg: 25.06
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder for a compact camera, by Olympus. Two front lenses, of which one moves for close
objects, two zoom lenses and a field lens. A real image is made inside, turned upright by prisms and
seen through an eyepiece. The prisms are given as plane or curved blocks of glass.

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
| 1 | 25.06 | 3 | 5.189 | 18.532 | 17.45 |
| 2 | 9.66 | 3 | 1.324 | 1.682 | 38.165 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -166.736 | 1 | 1.58423/30.49 |  |
| 2 | 24.823 | d2 | air |  |
| 3 | 19.156 | 3 | 1.58423/30.49 |  |
| 4 | 5.927 | d4 | air | asphere |
| 5 | 5.354 | 3.05 | 1.49241/57.66 | asphere |
| 6 | 11.786 | d6 | air |  |
| 7 | 26.871 | 2.35 | 1.49241/57.66 |  |
| 8 | -13.865 | d8 | air | asphere |
| 9 | 12.808 | 3 | 1.49241/57.66 |  |
| 10 | infinity | 2 | air |  |
| 11 | infinity | 39.5 | 1.49241/57.66 |  |
| 12 | -60 | 1 | air |  |
| 13 | 24.248 | 2.5 | 1.49241/57.66 | asphere |
| 14 | -63.12 | 13.5 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | -3.9364E-04 | -4.0289E-05 | 4.6427E-07 |
| 5 | 0 | -7.4338E-04 | -2.5099E-05 | 4.1116E-07 |
| 8 | 0 | 4.9749E-04 | -1.1879E-04 | 1.0396E-05 |
| 13 | 0 | 5.7843E-05 | -4.7032E-06 | 7.908E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 (wide) | 0.38 |  | 0.022 | printed | Eleventh embodiment, text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 (tele) | 1.02 |  | 0.011 | printed | Eleventh embodiment, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.399, 1.030 in the positions 1 to 2; the
  light reaches the eye with -0.50, -0.50 diopters (minus: spreading).
- The printed magnifications are a few percent below the ones from the paraxial calculation, at both
  zoom positions. For the edge of the field, real rays come closer to them.
- At the wide position a part of the light for the edge of the field misses surface 4.
- Spaces for an object at 1 m: position 1: d2 5.5, d4 5.189, d6 18.532, d8 17.45, printed
  magnification 0.364; position 2: d2 5.5, d4 1.324, d6 1.682, d8 38.165, printed magnification
  0.987.
- The table was read by an AI from the text of the patent and traced before it was taken.
