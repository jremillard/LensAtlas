# Zoom viewfinder, 0.45 to 1.15 times

- lens: US5570229A/embodiment-1
- source: US5570229A
- example: First embodiment, in text.md
- type: viewfinder
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 24.35
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder for a compact camera, by Olympus, with few lenses because the prisms have curved
faces that work as lenses too. Prisms are given as straight blocks of plastic.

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
- Half field: 24.35 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | d2 | d8 | d10 |
|---|---|---|---|
| 1 | 13.2841 | 1.7987 | 4.7846 |
| 2 | 7.6084 | 7.6717 | 4.5563 |
| 3 | 0.9929 | 7.2828 | 11.715 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.8762 | 8 | 1.58423/30.49 | asphere |
| 2 | 23.8917 | d2 | air |  |
| 3 | 6.2885 | 3.818 | 1.49241/57.66 |  |
| 4 | -30.7322 | 1.134 | air |  |
| 5 | -7.136 | 1 | 1.58423/30.49 |  |
| 6 | -10.628 | 0.1 | air |  |
| 7 | 6.7918 | 1.554 | 1.58423/30.49 |  |
| 8 | 6.1797 | d8 | air | asphere |
| 9 | 28.3087 | 1.981 | 1.49241/57.66 | asphere |
| 10 | -27.7633 | d10 | air |  |
| 11 | -10.1338 | 8 | 1.49241/57.66 |  |
| 12 | infinity | 1 | air |  |
| 13 | 11.52 | 27.5 | 1.49241/57.66 |  |
| 14 | infinity | 2.2 | air |  |
| 15 | 12.6374 | 4.3 | 1.49241/57.66 | asphere |
| 16 | -75.235 | 20.5 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 6.4607E-05 | 5.3885E-06 | -5.4892E-08 | -3.2008E-09 |
| 8 | 0 | 1.0061E-03 | 3.2571E-05 | 2.583E-06 | 0 |
| 9 | 0 | 2.3194E-04 | -3.9014E-06 | 1.586E-06 | -5.3786E-08 |
| 15 | 0 | -1.2849E-04 | 1.3471E-06 | -2.5112E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.45 |  | 0.006 | printed | First embodiment, text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 1.15 |  | 0.017 | printed | First embodiment, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.448, 0.692, 1.134 in the positions 1 to 3;
  the light reaches the eye with -0.54, -0.54, -0.48 diopters.
- The patent prints no conic constants, so K = 0.
- The table was read by an AI from the text of the patent and traced before it was taken.
