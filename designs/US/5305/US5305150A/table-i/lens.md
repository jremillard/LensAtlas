# Laser beam expander 10x, four lenses

- lens: US5305150A/table-i
- source: US5305150A
- example: Table I, FIG. 1, in text.md
- type: laser beam expander
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A lens that widens a parallel laser beam 10 times, by Lockheed. It has four glass lenses. It works
from ultraviolet at 365 nm to infrared at 1.3 micrometers without focusing again.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 2.
- Field: not given in the text.
- Image plane: none, the light leaves parallel. The last thickness is the one of the patent.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.6539 | 2 | 1.788310 / 47.394 | LAF21 |
| 2 | -13.266 | 73.239 | air |  |
| 3 | -203.1192 | 3 | 1.788310 / 47.394 | LAF21 |
| 4 | 36.1962 | 0.52 | air |  |
| 5 | 34.138 | 2 | 1.698951 / 30.067 | SF15 |
| 6 | 41.9489 | 0.254 | air |  |
| 7 | 53.9545 | 3.97 | 1.528554 / 76.960 | PK51 |
| 8 | -25.2566 | 10 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| beam_expansion | width of the beam behind the lens divided by the width in front |  | 10 |  | 0.5 | printed | title and text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last thickness is a choice of the patent; the light is parallel there.
- The patent also has a table with the indexes of the materials at 365, 486, 632.8, 820 and 1060 nm,
  see text.md.
- That table lists the index of the d line under 365 nm. So its columns are mixed up in the patent.
- The table gives an expansion of 9.562.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Aperture: the text says that the laser beam going in is 2 mm wide.
