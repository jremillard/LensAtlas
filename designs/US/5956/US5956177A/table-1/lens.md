# Telescope for setting the polar axis of an astronomical mount, with a wide converter

- lens: US5956177A/table-1
- source: US5956177A
- example: Table 1, in text.md
- type: telescope
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A small telescope in the polar axis of an astronomical mount, by Asahi Kogaku. The observer aims it
at the Polestar to set the axis parallel to that of the earth. Two lenses can be put in front of it.
They reduce the magnification and widen the view, so that the star is easier to find. From the
patent "Converter for polar-axis telescope".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 20 mm
  for drawings.
- Half field: 2.4 degrees.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -127.801 | 2.5 | 1.51742 / 52.4 | wide converter |
| 2 | 127.801 | 45.6 | air |  |
| 3 | 334.554 | 5 | 1.48749 / 70.2 | wide converter |
| 4 | -111.377 | 320 | air |  |
| 5 | 114.5 | 5.5 | 1.51633 / 64.1 |  |
| 6 | -66.762 | 0.08 | air |  |
| 7 | -67.433 | 3 | 1.62004 / 36.3 |  |
| 8 | -269.221 | 181.27 | air |  |
| 9 | infinity | 3 | 1.51633 / 64.1 | plate with the pattern of stars, front |
| 10 | infinity | 4.25 | air |  |
| 11 | 75.596 | 4.69 | 1.80518 / 25.4 |  |
| 12 | 11.041 | 6.89 | 1.60311 / 60.7 |  |
| 13 | -16.16 | 0.5 | air |  |
| 14 | 16.16 | 4.67 | 1.60311 / 60.7 |  |
| 15 | -36.2 |  | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| dioptre | convergence of the light behind the last surface | at the pupil of the eye | 0 | 1/m | 1.5 | printed | text: a telescope for the eye, so the light leaves nearly parallel |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table gives an angular magnification of 10.8. It is not printed. The light leaves with -1.01
  dioptres. It is -1.0 in all three tables, which shows that the tables are right.
- The table was read by an AI from the text of the patent and traced before it was taken.
