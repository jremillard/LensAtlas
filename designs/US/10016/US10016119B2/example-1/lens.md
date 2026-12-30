# Microscope objective for tissue, 13 elements

- lens: US10016119B2/example-1
- source: US10016119B2
- example: Example 1, in text.md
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
The numerical aperture is 0.7081 and the magnification 6.2855.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 0.108 from surface 1, in a medium 1.35784 / 57.71.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.7081.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.57 | 1.45846 / 67.82 | plane plate |
| 2 | infinity | 0.77 | 1.883 / 40.76 | plane plate |
| 3 | infinity | 0.03 | air |  |
| 4 | infinity | 0.9 | 1.883 / 40.76 |  |
| 5 | -1.705 | 0.05 | air |  |
| 6 | 5.805 | 1.05 | 1.43875 / 94.93 |  |
| 7 | -3.458 | 0.3 | air |  |
| 8 | infinity | 1.45 | 1.43875 / 94.93 |  |
| 9 | -1.502 | 0.4 | 1.755 / 52.32 |  |
| 10 | -3.718 | 0.4 | air |  |
| 11 | 2.38 | 0.4 | 1.755 / 52.32 |  |
| 12 | 1.502 | 1.45 | 1.43875 / 94.93 |  |
| 13 | -2.297 | 0.308 | air |  |
| 14 | -4.302 | 0.4 | 1.84666 / 23.88 |  |
| 15 | 2.196 | 1.1 | 1.755 / 52.32 |  |
| 16 | infinity | 1.185 | air |  |
| 17 | -1.342 | 0.4 | 1.6134 / 44.27 |  |
| 18 | 10.191 | 1.1 | 1.84666 / 23.88 |  |
| 19 | -2.164 | 0.4 | 1.6134 / 44.27 |  |
| 20 | -3.519 | 2.6 | air |  |
| 21 | 16.756 | 1.05 | 1.52249 / 59.84 |  |
| 22 | infinity | 0.1 | air |  |
| 23 | 5.007 | 1 | 1.755 / 52.32 |  |
| 24 | 7.066 | 0 | air |  |
| 25 | infinity | 1.87 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | object at the printed distance | -6.2855 |  | 0.0314 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
