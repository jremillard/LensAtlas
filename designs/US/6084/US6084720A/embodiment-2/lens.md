# Zoom viewfinder, second embodiment, magnification 0.431 to 1.145

- lens: US6084720A/embodiment-2
- source: US6084720A
- example: Second Embodiment, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: index and Abbe number
- configurations: 3
- object: infinity
- half_field_deg: 26 to 9.25
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder with a real picture for a camera by Olympus. The prisms that turn the picture
upright are listed as plane blocks of plastic, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is
  the distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13, the pupil of the eye, diameter 4.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 0.431 | 26 | 7.47 | 2.6 | 1.97 |
| 2 | 0.621 | not given | 4.07 | 3.73 | 4.24 |
| 3 | 1.145 | 9.25 | 0.45 | 0.45 | 11.14 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21.349 | 0.7 | 1.58423 / 30.49 | element 1 |
| 2 | 8.095 | d2 | air |  |
| 3 | 6.906 | 1.53 | 1.49241 / 57.66 | element 2 |
| 4 | -26.237 | d4 | air |  |
| 5 | 8.858 | 1.33 | 1.49241 / 57.66 | element 3 |
| 6 | 310.759 | d6 | air |  |
| 7 | -24.869 | 13 | 1.52542 / 55.78 | element 4 |
| 8 | infinity | 1.5 | air |  |
| 9 | 11.539 | 26.9 | 1.52542 / 55.78 | element 5 |
| 10 | infinity | 1.5 | air |  |
| 11 | 12.836 | 2.45 | 1.52542 / 55.78 | element 6 |
| 12 | -51.611 | 18.5 | air |  |
| 13 | infinity | 0 | air | stop, pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -12.9994 | 0.0025881 | -2.922200E-04 | 3.177400E-05 | -2.019700E-06 |
| 3 | -1.7007 | 4.004400E-04 | 3.430200E-06 | -1.726400E-07 | -7.240300E-07 |
| 5 | -5.6505 | 6.499600E-04 | -2.438600E-06 | 1.615400E-06 | 1.859400E-06 |
| 6 | -8.613 | 4.789500E-04 | 5.926100E-06 | 7.867100E-07 | 2.307800E-06 |
| 7 | 21.482 | -1.345300E-04 | -4.380300E-05 | 4.890300E-06 | 0 |
| 11 | 1.1927 | -1.848300E-04 | 5.810700E-08 | -4.655100E-08 | 2.807100E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.431 |  | 0.006 | printed | text, data of the example |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 1.145 |  | 0.006 | printed | text, data of the example |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed magnifications are 0.431 and 1.145; the table gives 0.427 and 1.143.
- Misprints corrected: the terms A10 of surfaces 2 and 3 are printed "-2.0197 x 10^6" and "-7.2403
  x 10^7", the minus signs of the exponents are lost. They are taken as 10^-6 and 10^-7. With them
  the light over the whole pupil of 4 mm leaves with 0.1 to 0.6 dioptres, no other power of ten
  comes near.
- No magnification is printed for the middle position.
- The table was read by an AI from the text of the patent and traced before it was taken.
