# Telescope for setting the polar axis of an astronomical mount

- lens: US5956177A/table-3
- source: US5956177A
- example: Table 3, in text.md
- type: telescope
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A small telescope in the polar axis of an astronomical mount, by Asahi Kogaku. The observer aims it
at the Polestar to set the axis parallel to that of the earth. This is the telescope without its
converter. From the patent "Converter for polar-axis telescope".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 20 mm
  for drawings.
- Half field: 1.8 degrees.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 114.5 | 5.5 | 1.51633 / 64.1 |  |
| 2 | -66.762 | 0.08 | air |  |
| 3 | -67.433 | 3 | 1.62004 / 36.3 |  |
| 4 | -269.221 | 181.27 | air |  |
| 5 | infinity | 3 | 1.51633 / 64.1 | plate with the pattern of stars, front |
| 6 | infinity | 4.25 | air |  |
| 7 | 75.596 | 4.69 | 1.80518 / 25.4 |  |
| 8 | 11.041 | 6.89 | 1.60311 / 60.7 |  |
| 9 | -16.16 | 0.5 | air |  |
| 10 | 16.16 | 4.67 | 1.60311 / 60.7 |  |
| 11 | -36.2 |  | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| dioptre | convergence of the light behind the last surface | at the pupil of the eye | 0 | 1/m | 1.5 | printed | text: a telescope for the eye, so the light leaves nearly parallel |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table gives an angular magnification of 15.1. It is not printed. The light leaves with -1.02
  dioptres. It is -1.0 in all three tables, which shows that the tables are right.
- The table was read by an AI from the text of the patent and traced before it was taken.
