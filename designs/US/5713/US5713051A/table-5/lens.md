# Zoom viewfinder, angular magnification 0.35 to 0.648

- lens: US5713051A/table-5
- source: US5713051A
- example: Table 5 in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Asahi Kogaku Kogyo Kabushiki Kaisha: the eye looks through it and sees the
scene 0.35 to 0.648 times as large as without it. The patent's title is "Lens shutter camera
including zoom lens".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 2.6 mm for
  drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | d2 | d4 |
|---|---|---|---|
| 1 | 0.35 | 0.5 | 14.39 |
| 2 | 0.648 | 11.89 | 3 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.8 | 4.5 | 1.49186 / 57.4 | element 1 |
| 2 | -190.341 | d2 | air |  |
| 3 | 65.2 | 1.5 | 1.49186 / 57.4 | element 2 |
| 4 | 8.081 | d4 | air |  |
| 5 | -7.056 | 1 | 1.67003 / 47.3 | element 3 |
| 6 | 34.7 | 5.37 | air |  |
| 7 | infinity | 2.93 | 1.60311 / 60.7 | element 4 |
| 8 | -12.536 | 0.3 | air |  |
| 9 | -30.259 | 2.23 | 1.49186 / 57.4 | element 5 |
| 10 | -15.42 | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.35 |  | 0.007 | printed | Table 5 in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.648 |  | 0.013 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent also has a table for close subjects, with a weak wedge of glass between the first two
  lenses that turns the line of sight. It is not in this table.
- The light leaves with -0.9, -0.6 dioptres (1/m; negative: as from an object in front of the eye)
  at the two positions. One wrong radius would change that by much more, so it checks the whole
  table.
- The patent's table does not say where the eye is; 15 mm behind the last surface is a choice. It
  changes the last digit of the values only.
- The table was read by an AI from the text of the patent and traced before it was taken.
