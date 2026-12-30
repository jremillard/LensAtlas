# Zoom viewfinder, 0.417 to 0.736 times

- lens: US6088156A/embodiment-4
- source: US6088156A
- example: Fourth embodiment, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder for a compact camera, by Olympus. Three moving lenses (negative, positive,
negative) and a field lens. A real image is made inside, turned upright by prisms and seen through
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
- Field: not given in the text.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | d2 | d4 | d6 |
|---|---|---|---|
| 1 | 9.13 | 5.671 | 5.091 |
| 2 | 1.679 | 1.049 | 17.164 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.444 | 1 | 1.58362/30.37 | asphere |
| 2 | 128.256 | d2 | air |  |
| 3 | 7.656 | 5.22 | 1.49260/58.02 |  |
| 4 | -13.8 | d4 | air | asphere |
| 5 | -36.59 | 1 | 1.58362/30.37 |  |
| 6 | 71.209 | d6 | air | asphere |
| 7 | 13.636 | 2.9 | 1.49260/58.02 |  |
| 8 | infinity | 1 | air |  |
| 9 | 33.405 | 39.5 | 1.49260/58.02 |  |
| 10 | infinity | 1 | air |  |
| 11 | 17.509 | 2.5 | 1.49260/None |  |
| 12 | -64.396 | 13.5 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 3.0788E-05 | -4.0427E-05 | 6.2311E-06 |
| 4 | 0 | 6.5521E-04 | 5.8398E-06 | 1.053E-07 |
| 6 | 0 | 8.6696E-06 | -1.9119E-07 | 3.5113E-07 |
| 12 | 0 | 4.91E-05 | -1.7743E-06 | 4.2481E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 (wide) | 0.417 |  | 0.006 | printed | Fourth embodiment, text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 (tele) | 0.736 |  | 0.006 | printed | Fourth embodiment, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.420, 0.735 in the positions 1 to 2; the
  light reaches the eye with -0.51, -0.51 diopters (minus: spreading).
- The fourteenth embodiment has the same finder. It prints -63.396 for the last radius and 5.67 for
  the second space; the values here, -64.396 and 5.671, give the usual -0.5 diopters.
- Spaces for an object at 0.6 m (from the fourteenth embodiment): position 1: d2 8.886, d4 5.915, d6
  5.091, printed magnification 0.423; position 2: d2 0.958, d4 1.77, d6 17.164, printed
  magnification 0.783.
- The camera lens sees 28.04 to 15.39 degrees; from the printed field factors of similar finders
  this one shows about 24 to 13 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
