# Zoom viewfinder, angular magnification 0.38 to 0.7

- lens: US5713051A/table-3
- source: US5713051A
- example: Table 3 in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Asahi Kogaku Kogyo Kabushiki Kaisha: the eye looks through it and sees the
scene 0.38 to 0.7 times as large as without it. The patent's title is "Lens shutter camera including
zoom lens".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 2.8 mm for
  drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | d2 | d4 |
|---|---|---|---|
| 1 | 0.38 | 0.5 | 18.3 |
| 2 | 0.7 | 15.8 | 3 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.8 | 4.5 | 1.49186 / 57.4 | element 1 |
| 2 | -2221.231 | d2 | air |  |
| 3 | 55.555 | 1.21 | 1.49186 / 57.4 | element 2 |
| 4 | 9.68 | d4 | air |  |
| 5 | -8.327 | 1 | 1.60311 / 60.7 | element 3 |
| 6 | 50.845 | 7.33 | air |  |
| 7 | infinity | 2.23 | 1.60311 / 60.7 | element 4 |
| 8 | -11.78 | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.38 |  | 0.0076 | printed | Table 3 in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.7 |  | 0.014 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent also has a table for close subjects, with a weak wedge of glass between the first two
  lenses that turns the line of sight. It is not in this table.
- The light leaves with -1.2, -1.2 dioptres (1/m; negative: as from an object in front of the eye)
  at the two positions. One wrong radius would change that by much more, so it checks the whole
  table.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- The table was read by an AI from the text of the patent and traced before it was taken.
