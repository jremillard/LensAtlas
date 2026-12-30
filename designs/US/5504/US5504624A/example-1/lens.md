# Zoom telescope or binocular with separate dioptre setting, 5.9 to 11.6 times

- lens: US5504624A/example-1
- source: US5504624A
- example: Example 1, in text.md
- type: telescope
- elements: 8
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

| position | d7 | d9 | d12 | half field (deg) |
|---|---|---|---|---|
| 1 | 12.2 | 8.2 | 14.96 | 2.5 |
| 2 | 7.61 | 18.72 | 9.02 | 1.94 |
| 3 | 5.51 | 25.54 | 4.3 | 1.67 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.948 | 4.63 | 1.51633 / 64.1 |  |
| 2 | -34.372 | 1.35 | 1.62004 / 36.3 |  |
| 3 | -115.196 | 25.05 | air |  |
| 4 | infinity | 28.64 | 1.56883 / 56.3 |  |
| 5 | infinity | 1.68 | air |  |
| 6 | infinity | 28.64 | 1.56883 / 56.3 |  |
| 7 | infinity | d7 | air |  |
| 8 | -46.072 | 1.1 | 1.51633 / 64.1 |  |
| 9 | 18.902 | d9 | air |  |
| 10 | 49.608 | 1.1 | 1.80518 / 25.4 |  |
| 11 | 9.04 | 5.47 | 1.71300 / 53.8 |  |
| 12 | -14.836 | d12 | air |  |
| 13 | 17.088 | 2.19 | 1.51633 / 64.1 |  |
| 14 | -66.424 | 10 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_objective_1 | focal length of surfaces 1 to 9 | position 1 | 100 | mm | 0.3 | printed | Example 1 (f_o) |
| f_eyepiece_1 | focal length of surfaces 10 to 14 | position 1 | 16.949 | mm | 0.068 | printed | Example 1 (f_e) |
| f_objective_2 | focal length of surfaces 1 to 9 | position 2 | 127.149 | mm | 0.381 | printed | Example 1 (f_o) |
| f_eyepiece_2 | focal length of surfaces 10 to 14 | position 2 | 14.125 | mm | 0.057 | printed | Example 1 (f_e) |
| f_objective_3 | focal length of surfaces 1 to 9 | position 3 | 145.188 | mm | 0.436 | printed | Example 1 (f_o) |
| f_eyepiece_3 | focal length of surfaces 10 to 14 | position 3 | 12.473 | mm | 0.05 | printed | Example 1 (f_e) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Light enters parallel and leaves parallel for the eye. The prisms that turn the image upright are
  drawn out as two flat glass blocks. The first nine surfaces are the objective, the rest is the
  eyepiece.
- The table was read by an AI from the text of the patent and traced before it was taken.
