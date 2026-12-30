# Laser beam expander 5x, four lenses

- lens: US5329404A/table-i
- source: US5329404A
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

A lens that widens a parallel laser beam 5 times, by Lockheed. It has four glass lenses. It works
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
| 1 | -5.8219 | 2 | 1.788310 / 47.394 | LAF21 |
| 2 | -10.1785 | 67.7952 | air |  |
| 3 | -180.8825 | 3 | 1.788310 / 47.394 | LAF21 |
| 4 | 47.5947 | 0.52 | air |  |
| 5 | 40.6509 | 2 | 1.698951 / 30.067 | SF15 |
| 6 | 50.201 | 0.254 | air |  |
| 7 | 99.8816 | 3.97 | 1.528554 / 76.960 | PK51 |
| 8 | -25.5475 | 10 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| beam_expansion | width of the beam behind the lens divided by the width in front |  | 5 |  | 0.25 | printed | title and text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last thickness is a choice of the patent; the light is parallel there.
- The patent also has a table with the indexes of the materials at 365, 486, 632.8, 820 and 1060 nm,
  see text.md.
- That table lists the index of the d line under 365 nm. So its columns are mixed up in the patent.
- The table gives an expansion of 4.829.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Aperture: the text says that the laser beam going in is 2 mm wide.
