# Relay for laser beam waists of several colors, -16.7x

- lens: US5946141A/table-3
- source: US5946141A
- example: Table 3, in text.md
- type: relay
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -16.67
- wavelength_um: 0.5876
- reading: AI

## Description

A small relay that takes the narrowest point (waist) of three laser beams of different color and
images it, enlarged, to one common place. A single lens is followed by a cemented pair of glasses
with special dispersion.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index and Abbe number are at the d line.

## System

- Object at a distance of 3.435 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.819 | 2 | 1.52855 / 76.96 | PK51a |
| 2 | -6.834 | 9.102 | air |  |
| 3 | 103.076 | 2 | 1.56500 / 52.96 | ADF1 |
| 4 | 2.548 | 2.431 | 1.52855 / 76.96 | PK51a |
| 5 | -9.848 | 129.877 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance |  | 129.877 | mm | 3 | printed | last spacing |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The magnification is calculated.
- Powers of the parts over the power of the whole, printed and calculated: negative lens -1.853 and
  -1.819, last lens 2.233 and 2.062, first lens 1.6 and 1.490.
- The waist of a laser beam does not lie exactly at the ordinary image; the text says that the image
  plane may lie farther away.
- The table was read by an AI from the text of the patent and traced before it was taken.
