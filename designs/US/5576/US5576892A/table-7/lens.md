# Zoom binocular with an achromatic objective, 6 to 11.8 times

- lens: US5576892A/table-7
- source: US5576892A
- example: Table 7 in text.md
- type: telescope
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 2.67
- wavelength_um: 0.5876
- reading: AI

## Description

One half of a zoom binocular from Asahi: objective with a negative moving lens, prism, and a zoom
eyepiece of three lenses. It magnifies 6 to 11.8 times.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Half field: 2.67 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The eye relief is not printed; the
  last thickness of 15 mm is only for drawings.

| position | half field (deg) | d7 | d9 | d14 |
|---|---|---|---|---|
| 1 | 2.67 | 12.35 | 9.55 | 12.51 |
| 2 | 1.94 | 5.78 | 21.55 | 7.07 |
| 3 | 1.58 | 2.75 | 30.82 | 0.84 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.573 | 5.24 | 1.51633 / 64.1 | element 1 |
| 2 | -33.768 | 1.52 | 1.62004 / 36.3 | element 2 |
| 3 | -95.352 | 28.57 | air |  |
| 4 | infinity | 32.38 | 1.56883 / 56.3 | plate or prism, drawn straight |
| 5 | infinity | 1.91 | air |  |
| 6 | infinity | 28.57 | 1.56883 / 56.3 | plate or prism, drawn straight |
| 7 | infinity | d7 | air |  |
| 8 | -160.979 | 1.24 | 1.492 / 54.7 | element 3 |
| 9 | 14.802 | d9 | air |  |
| 10 | -63.592 | 1.24 | 1.80518 / 25.4 | element 4 |
| 11 | 14.623 | 6.57 | 1.713 / 53.8 | element 5 |
| 12 | -17.104 | 0.38 | air |  |
| 13 | 50.774 | 3.52 | 1.492 / 57.4 | element 6 |
| 14 | -27.452 | d14 | air |  |
| 15 | 24.422 | 2.67 | 1.51633 / 64.1 | element 7 |
| 16 | 186.044 | 15 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 6 |  | 0.06 | printed | Table 7 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 8.96 |  | 0.0896 | printed | Table 7 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 11.83 |  | 0.1183 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 5.941, 8.907, 11.814 in the positions 1 to 3;
  the light reaches the eye with -1.13 to -1.01 diopters. The minus sign is left out: the prism,
  drawn straight here, turns the picture upright.
- The angular magnification is the printed focal length f_0 of the first two groups divided by f_e
  of the eyepiece. The surfaces 4 to 7 are the prism that turns the picture upright, drawn straight.
- The light leaves with about -1 diopter, as the claims say.
- The table was read by an AI from the text of the patent and traced before it was taken.
