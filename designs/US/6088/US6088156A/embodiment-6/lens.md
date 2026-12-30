# Zoom viewfinder, 0.443 to 0.86 times

- lens: US6088156A/embodiment-6
- source: US6088156A
- example: Sixth embodiment, in text.md
- type: viewfinder
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder for a compact camera, by Olympus. Two negative front lenses, two moving groups and
a prism that turns the light once. A real image is made inside, turned upright by prisms and seen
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
- Field: not given in the text.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | d4 | d8 | d10 |
|---|---|---|---|
| 1 | 13.381 | 1.5 | 1 |
| 2 | 3.795 | 6.181 | 5.906 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 427.621 | 1 | 1.5842/30.5 |  |
| 2 | 21.907 | 4.83 | air | asphere |
| 3 | -26.983 | 1 | 1.5842/30.5 |  |
| 4 | 97.412 | d4 | air |  |
| 5 | 5.25 | 3.7 | 1.4924/57.7 | asphere |
| 6 | -25.997 | 0.2 | air |  |
| 7 | 11.548 | 2.41 | 1.5842/30.5 |  |
| 8 | 3.9 | d8 | air |  |
| 9 | 9.536 | 1.75 | 1.4924/57.7 | asphere |
| 10 | 108.9 | d10 | air |  |
| 11 | infinity | 12 | 1.4924/57.7 |  |
| 12 | -11.59 | 0.7 | air |  |
| 13 | infinity | 29 | 1.4924/57.7 |  |
| 14 | infinity | 0.7 | air |  |
| 15 | 17.326 | 2.3 | 1.4924/57.7 | asphere |
| 16 | -24.527 | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 1.1783E-04 | -1.1803E-05 | 2.0704E-07 |
| 5 | 0 | -8.6055E-04 | -5.1448E-06 | -1.0653E-06 |
| 9 | 0 | 3.9471E-04 | -3.6821E-05 | 1.463E-06 |
| 15 | 0 | -1.1542E-04 | 3.4242E-06 | -6.9852E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 (wide) | 0.443 |  | 0.012 | printed | Sixth embodiment, text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 (tele) | 0.86 |  | 0.0069 | printed | Sixth embodiment, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.454, 0.866 in the positions 1 to 2; the
  light reaches the eye with -0.50, -0.50 diopters (minus: spreading).
- The printed magnifications are a few percent below the ones from the paraxial calculation, at both
  zoom positions. For the edge of the field, real rays come closer to them.
- The lenses are those of the first embodiment, but the asphere of the front group is on surface 2
  instead of surface 4. The edge of the field is not sharp at the wide position.
- The camera lens sees 28.04 to 15.39 degrees; from the printed field factors of similar finders
  this one shows about 24 to 13 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
