# Relay for laser beam waists of several colors, -18.4x

- lens: US5946141A/table-1
- source: US5946141A
- example: Table 1, in text.md
- type: relay
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -18.42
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

- Object at a distance of 4.977 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.9 | 1.6 | 1.48656 / 84.47 | FK51 |
| 2 | -3.74 | 0.1 | air |  |
| 3 | -10.88 | 1.6 | 1.558361 / 54.16 | KzFSN2 |
| 4 | 2.3 | 3 | 1.48656 / 84.47 | FK51 |
| 5 | -5.72 | 137.535 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance |  | 137.535 | mm | 3 | printed | last spacing |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The magnification is calculated.
- Powers of the parts over the power of the whole, printed and calculated: negative lens -2.129 and
  -2.209, last lens 2.126 and 1.874, first lens 1.15 and 1.126.
- The waist of a laser beam does not lie exactly at the ordinary image; the text says that the image
  plane may lie farther away.
- The table was read by an AI from the text of the patent and traced before it was taken.
