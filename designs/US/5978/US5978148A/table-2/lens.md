# Laser beam expander 1.3 x for a surveying laser

- lens: US5978148A/table-2
- source: US5978148A
- example: Table 2 in text.md
- type: laser beam expander
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- magnification: 1.3
- wavelength_um: 0.635
- reading: AI

## Description

A negative and a positive lens that widen the parallel beam of a laser 1.3 times, for a surveying
instrument that draws a level line with a turning laser beam. By Asahi Kogaku (Pentax). It works
together with the collimating lens of Table 1; both are corrected for color on their own.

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
| 1 | -59 | 2.5 | 1.60003 / 38.0 | front element |
| 2 | 237.849 | 23.09 | air |  |
| 3 | infinity | 3.5 | 1.69065 / 53.2 | rear element |
| 4 | -72.48 | 100 | air |  |

Materials are index / Abbe number, glasses of Ohara.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_front | focal length of the front element | surfaces 1 to 2 | -78.537 | mm | 0.02 | printed | Table 14 in text.md |
| f_rear | focal length of the rear element | surfaces 3 to 4 | 104.945 | mm | 0.02 | printed | Table 14 in text.md |
| beam_magnification | width of the parallel beam behind the lens divided by the width in front |  | 1.3 |  | 0.05 | printed | text above Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
