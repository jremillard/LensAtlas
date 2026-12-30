# Zoom viewfinder, 0.45 to 1.125 times

- lens: US5956178A/embodiment-1
- source: US5956178A
- example: Embodiment 1 in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 28.25
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Nikon Corporation from the patent "Keplerian variable magnification
viewfinder". It has 5 elements and 5 aspheric surfaces and shows the scene 0.45 to 1.125 times as
large as the bare eye sees it.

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
- Half field: 28.25 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 28.25 | 11.98431 | 0.91953 | 14.36497 |
| 2 | not given | 7.88953 | 1.50549 | 17.87379 |
| 3 | 10.4 | 2.3853 | 5.28746 | 19.59605 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15.5788 | 1 | 1.58518 / 30.24 | element 1 |
| 2 | 15.1272 | d2 | air | asphere |
| 3 | 8.9329 | 2.6 | 1.49108 / 57.57 | element 2, asphere |
| 4 | -7.6236 | d4 | air | asphere |
| 5 | 48.4787 | 1 | 1.58518 / 30.24 | element 3 |
| 6 | 9.8203 | d6 | air |  |
| 7 | 11.8661 | 2.7 | 1.49108 / 57.57 | element 4, asphere |
| 8 | -28.8226 | 3.6941 | air |  |
| 9 | infinity | 1 | 1.52216 / 58.8 | plate or prism, drawn straight |
| 10 | infinity | 8.39 | air |  |
| 11 | infinity | 15.24 | 1.5711 / 33.59 | plate or prism, drawn straight |
| 12 | infinity | 1 | air |  |
| 13 | 20.3196 | 3 | 1.49108 / 57.57 | element 5, asphere |
| 14 | -20.3618 | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.8735 | -1.483E-04 | 2.7355E-05 | -1.5592E-06 | 2.8662E-08 | 0 | 0 | 0 |
| 3 | -3.6547 | -4.0522E-04 | -5.37E-05 | -1.2869E-07 | -6.1247E-08 | -1.219E-08 | -8.1511E-10 | 5.1698E-12 |
| 4 | -0.3411 | -1.3346E-04 | -6.4237E-05 | 3.7258E-06 | -3.9901E-07 | 0 | 0 | 0 |
| 7 | -3.5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 13 | -4.3287 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.45 |  | 0.006 | printed | Embodiment 1 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.636 |  | 0.0064 | printed | Embodiment 1 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 1.125 |  | 0.0112 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.450, 0.636, 1.125 in the positions 1 to 3;
  the light reaches the eye with -1.00 diopters. The picture is upside down in the calculation
  (minus sign); the prism of the real finder turns it upright.
- Misprint corrected: A4 of surface 4 is printed as +1.33460 x 10^-4 and taken with a minus sign
  (embodiment 2 and its siblings have a minus sign). The view through the finder is then sharp at
  all three positions; as printed the light spreads eight times as much.
- The table was read by an AI from the text of the patent and traced before it was taken.
