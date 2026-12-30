# Laser beam expander 2.07 x for a surveying laser

- lens: US5978148A/table-6
- source: US5978148A
- example: Table 6 in text.md
- type: laser beam expander
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- magnification: 2.07
- wavelength_um: 0.635
- reading: AI

## Description

A negative and a positive lens that widen the parallel beam of a laser 2.07 times, for a surveying
instrument that draws a level line with a turning laser beam. By Asahi Kogaku (Pentax). It works
together with the collimating lens of Table 5; the two correct each other for color.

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
| 1 | 166.594 | 2.5 | 1.83925 / 23.8 | front element |
| 2 | 25.516 | 36.37 | air |  |
| 3 | -1170.933 | 3.8 | 1.45488 / 90.3 | rear element |
| 4 | -33.184 | 100 | air |  |

Materials are index / Abbe number, glasses of Ohara.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_front | focal length of the front element | surfaces 1 to 2 | -36.194 | mm | 0.02 | printed | Table 14 in text.md |
| f_rear | focal length of the rear element | surfaces 3 to 4 | 75 | mm | 0.02 | printed | Table 14 in text.md |
| beam_magnification | width of the parallel beam behind the lens divided by the width in front |  | 2.07 |  | 0.02 | printed | text above Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
