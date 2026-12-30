# Microscope objective for tissue, 13 elements

- lens: US10016119B2/example-4
- source: US10016119B2
- example: Example 4, in text.md
- type: microscope objective
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope objective for tissue by Olympus from the patent "Objective optical system". It has 13
elements with spherical surfaces only. The object lies in a watery medium with an index of 1.35784.
The numerical aperture is 0.7021 and the magnification 6.086.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 0.099 from surface 1, in a medium 1.35784 / 57.71.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.7021.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.46 | 1.45846 / 67.82 | plane plate |
| 2 | infinity | 0.902 | 1.883 / 40.76 | plane plate |
| 3 | infinity | 0.03 | air |  |
| 4 | infinity | 0.9 | 1.883 / 40.76 |  |
| 5 | -1.731 | 0.05 | air |  |
| 6 | 7.105 | 1.05 | 1.43875 / 94.93 |  |
| 7 | -2.754 | 0.3 | air |  |
| 8 | infinity | 1.433 | 1.43875 / 94.93 |  |
| 9 | -1.502 | 0.354 | 1.755 / 52.32 |  |
| 10 | -4.31 | 0.385 | air |  |
| 11 | 2.405 | 0.4 | 1.755 / 52.32 |  |
| 12 | 1.502 | 1.417 | 1.43875 / 94.93 |  |
| 13 | -2.237 | 0.301 | air |  |
| 14 | -4.684 | 0.4 | 1.84666 / 23.88 |  |
| 15 | 2.033 | 1.084 | 1.755 / 52.32 |  |
| 16 | infinity | 1.19 | air |  |
| 17 | -1.346 | 0.4 | 1.6134 / 44.27 |  |
| 18 | 10.596 | 1.097 | 1.84666 / 23.88 |  |
| 19 | -2.136 | 0.4 | 1.6134 / 44.27 |  |
| 20 | -3.439 | 2.593 | air |  |
| 21 | 15.778 | 1.03 | 1.52249 / 59.84 |  |
| 22 | infinity | 0.1 | air |  |
| 23 | 5.003 | 0.978 | 1.755 / 52.32 |  |
| 24 | 7.083 | 0 | air |  |
| 25 | infinity | 3 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | object at the printed distance | -6.086 |  | 0.0304 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
