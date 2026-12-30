# Zoom viewfinder, 0.40441 to 0.71896 times

- lens: US5687023A/embodiment-7
- source: US5687023A
- example: Embodiment 7 in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 27.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Nikon Corporation from the patent "Keplerian zoom finder optical system". It
has 5 elements and 5 aspheric surfaces and shows the scene 0.40441 to 0.71896 times as large as the
bare eye sees it.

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
- Half field: 27.65 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | d2 | d4 |
|---|---|---|
| 1 | 5.75327 | 1.17233 |
| 2 | 3.102 | 3.15887 |
| 3 | 1.11355 | 5.80761 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.0459 | 1 | 1.5741 / 35.09 | element 1, asphere |
| 2 | 18.3751 | d2 | air |  |
| 3 | 8.4554 | 3 | 1.49108 / 57.57 | element 2, asphere |
| 4 | -6.4054 | d4 | air |  |
| 5 | -17.303 | 1 | 1.5741 / 35.09 | element 3, asphere |
| 6 | -444.3384 | 10.4 | air |  |
| 7 | 9.2776 | 3 | 1.49108 / 57.57 | element 4, asphere |
| 8 | -33.9374 | 3.4 | air |  |
| 9 | infinity | 1.2 | 1.52216 / 58.8 | plate or prism, drawn straight |
| 10 | infinity | 8.4 | air |  |
| 11 | infinity | 16.2 | 1.49108 / 57.57 | plate or prism, drawn straight |
| 12 | infinity | 1 | air |  |
| 13 | 19.205 | 2.8 | 1.49108 / 57.57 | element 5, asphere |
| 14 | -24.5 | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A8 | A10 |
|---|---|---|---|
| 1 | -4.6794 | -2.1767E-05 | 2.7807E-06 |
| 3 | -8.3313 | -4.1443E-06 | 2.4172E-07 |
| 5 | -0.164 | 8.6673E-07 | 0 |
| 7 | -2.2 | 0 | 0 |
| 13 | -2.7 | -1E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.40441 |  | 0.006 | printed | Embodiment 7 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.53922 |  | 0.006 | printed | Embodiment 7 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 0.71896 |  | 0.0072 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 2H' = 4.0 for the pupil of the eye, 15 mm behind the last lens, and calls it a
  radius.
- Calculated for an object at infinity: magnifications 0.404, 0.539, 0.719 in the positions 1 to 3;
  the light reaches the eye with -1.00 diopters. The picture is upside down in the calculation
  (minus sign); the prism of the real finder turns it upright.
- The patent prints an eyesight of -1.00 diopters, and the table gives the same.
- The k of the patent is 1 + K. The sag of three surfaces at a quarter of their radius is printed as
  a check, and it follows from the table with k = 1 + K.
- Surface 9 carries the reticle in the first picture. Two mirrors in the wide air spaces and a prism
  turn the picture upright; here the path is drawn straight.
- The high terms of surfaces 1 and 3 have misprints. Printed: C8 = -2.1767 x 10^-5 and C10 = -2.7807
  x 10^-6 for surface 1, C8 = -4.1443 x 10^-5 and C10 = 2.4172 x 10^-7 for surface 3. Used here: C10
  of surface 1 with a plus sign, and C8 of surface 3 with 10^-6. Then the printed sag ratios (33)
  3.030 and (34) 2.817 follow. No other signs and powers of ten do that.
- The table was read by an AI from the text of the patent and traced before it was taken.
