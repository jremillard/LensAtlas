# Zoom viewfinder, 0.42 to 0.745 times

- lens: US6088156A/embodiment-5
- source: US6088156A
- example: Fifth embodiment, in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder for a compact camera, by Olympus. Negative front lens, moving positive lens and a
field lens. A real image is made inside, turned upright by prisms and seen through an eyepiece. The
prisms are given as plane or curved blocks of glass.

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

| position | d2 | d4 |
|---|---|---|
| 1 | 3.714 | 17.1 |
| 2 | 0.95 | 27.25 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.474 | 1 | 1.5842/30.5 | asphere |
| 2 | -469.147 | d2 | air |  |
| 3 | 18.744 | 3 | 1.4924/57.7 |  |
| 4 | -5.592 | d4 | air | asphere |
| 5 | 14.255 | 3 | 1.4924/57.7 |  |
| 6 | infinity | 2 | air |  |
| 7 | infinity | 39.5 | 1.4924/57.7 |  |
| 8 | -60 | 1 | air |  |
| 9 | 24.248 | 2.5 | 1.4924/57.7 | asphere |
| 10 | -63.12 | 13.5 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -4.3262E-04 | -7.4538E-05 | 1.2197E-05 |
| 4 | 0 | 4.5952E-04 | 6.9408E-06 | 9.4103E-07 |
| 9 | 0 | 5.7843E-05 | -4.7032E-06 | 7.908E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 (wide) | 0.42 |  | 0.006 | printed | Fifth embodiment, text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 (tele) | 0.745 |  | 0.006 | printed | Fifth embodiment, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.421, 0.746 in the positions 1 to 2; the
  light reaches the eye with -0.50, -0.50 diopters (minus: spreading).
- The camera lens sees 28.04 to 15.39 degrees; from the printed field factors of similar finders
  this one shows about 24 to 13 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
