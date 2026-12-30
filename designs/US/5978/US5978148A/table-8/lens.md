# Laser beam expander 1.7 x for a surveying laser

- lens: US5978148A/table-8
- source: US5978148A
- example: Table 8 in text.md
- type: laser beam expander
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- magnification: 1.7
- wavelength_um: 0.635
- reading: AI

## Description

A negative and a positive lens that widen the parallel beam of a laser 1.7 times, for a surveying
instrument that draws a level line with a turning laser beam. By Asahi Kogaku (Pentax). It works
together with the collimating lens of Table 7; the two correct each other for color.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 635 nm, the Abbe number at the d line.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves parallel. The last thickness is a free choice.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.796 | 2.5 | 1.79857 / 25.4 | front element |
| 2 | 29.16 | 36.79 | air |  |
| 3 | -122.664 | 3.8 | 1.45488 / 90.3 | rear element |
| 4 | -32.265 | 100 | air |  |

Materials are index / Abbe number, glasses of Ohara.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_front | focal length of the front element | surfaces 1 to 2 | -55.401 | mm | 0.02 | printed | Table 14 in text.md |
| f_rear | focal length of the rear element | surfaces 3 to 4 | 94.998 | mm | 0.02 | printed | Table 14 in text.md |
| beam_magnification | width of the parallel beam behind the lens divided by the width in front |  | 1.7 |  | 0.02 | printed | text above Table 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 39.79 for the space between the lenses. It is 36.79: only then does the light
  leave parallel, as in the other four expanders (calculated 36.792); with 39.79 it converges to a
  point 1.7 m behind the lens.
- `beam_magnification`: the table gives 1.715, and so does the ratio of the printed focal lengths,
  1.715. The text rounds it to 1.70.
- The table was read by an AI from the text of the patent and traced before it was taken.
