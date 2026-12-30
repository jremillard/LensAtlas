# Zoom telescope or binocular with separate dioptre setting, 7.0 to 15.0 times

- lens: US5504624A/example-2
- source: US5504624A
- example: Example 2, in text.md
- type: telescope
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A telescope for one eye or half of a binocular whose magnification can be changed. The setting for
the eye stays right while zooming. By Asahi Optical (Pentax).

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: see the table.
- Image plane: none, the light leaves parallel. The last thickness is a free choice.

| position | d7 | d9 | d11 | d14 | half field (deg) |
|---|---|---|---|---|---|
| 1 | 18.84 | 9.09 | 12.39 | 4 | 2.7 |
| 2 | 13.92 | 19.85 | 6.54 | 4 | 1.86 |
| 3 | 11.57 | 27.87 | 0.89 | 4 | 1.54 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.982 | 5.59 | 1.51009 / 63.6 |  |
| 2 | -47.887 | 1.8 | 1.62364 / 36.5 |  |
| 3 | -161.038 | 40.7 | air |  |
| 4 | infinity | 34 | 1.56883 / 56.3 |  |
| 5 | infinity | 2 | air |  |
| 6 | infinity | 33 | 1.56883 / 56.3 |  |
| 7 | infinity | d7 | air |  |
| 8 | -26.742 | 1.34 | 1.51633 / 64.1 |  |
| 9 | 22.235 | d9 | air |  |
| 10 | 41.073 | 5 | 1.71300 / 53.8 |  |
| 11 | -19.675 | d11 | air |  |
| 12 | 20.784 | 5.88 | 1.60311 / 60.7 |  |
| 13 | -11.072 | 1.3 | 1.76182 / 26.6 |  |
| 14 | 89.368 | d14 | air |  |
| 15 | 19.736 | 3 | 1.51633 / 64.1 |  |
| 16 | -484.218 | 10 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_objective_1 | focal length of surfaces 1 to 9 | position 1 | 130.824 | mm | 0.392 | printed | Example 2 (f_o) |
| f_eyepiece_1 | focal length of surfaces 10 to 16 | position 1 | 18.62 | mm | 0.074 | printed | Example 2 (f_e) |
| f_objective_2 | focal length of surfaces 1 to 9 | position 2 | 173.777 | mm | 0.521 | printed | Example 2 (f_o) |
| f_eyepiece_2 | focal length of surfaces 10 to 16 | position 2 | 15.799 | mm | 0.063 | printed | Example 2 (f_e) |
| f_objective_3 | focal length of surfaces 1 to 9 | position 3 | 206.075 | mm | 0.618 | printed | Example 2 (f_o) |
| f_eyepiece_3 | focal length of surfaces 10 to 16 | position 3 | 13.782 | mm | 0.055 | printed | Example 2 (f_e) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Light enters parallel and leaves parallel for the eye. The prisms that turn the image upright are
  drawn out as two flat glass blocks. The first nine surfaces are the objective, the rest is the
  eyepiece.
- Surface 14 is followed by the space for the dioptre setting: 0.26, 4.00 and 5.35 for -3.5, -1 and
  0 dioptres. 4.00 is used at all magnifications.
- The table was read by an AI from the text of the patent and traced before it was taken.
