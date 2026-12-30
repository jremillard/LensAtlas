# Rear conversion lens, 9 elements

- lens: US9638892B2/example-1
- source: US9638892B2
- example: Example 1, in text.md
- type: teleconverter
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A rear conversion lens by Sony from the patent "Rear conversion lens". It has 9 elements with
spherical surfaces only.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of -38 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3 | 1.517 / 64.20 | plane plate |
| 2 | infinity | 10.6 | air |  |
| 3 | 156 | 1.7 | 1.883 / 40.80 |  |
| 4 | 18.4 | 8.2 | 1.64 / 34.57 |  |
| 5 | -200.9 | 1.7 | 1.729 / 54.67 |  |
| 6 | 35.85 | 11.17 | air |  |
| 7 | -42.5 | 2 | 1.729 / 54.67 |  |
| 8 | 100.3 | 1 | air |  |
| 9 | 64.4 | 4.5 | 1.62 / 36.30 |  |
| 10 | -125 | 0.71 | air |  |
| 11 | 52.2 | 11 | 1.593 / 35.45 |  |
| 12 | -22.35 | 6.3 | 1.834 / 37.34 |  |
| 13 | 27.8 | 10.5 | 1.541 / 47.00 |  |
| 14 | -168 | 0.51 | air |  |
| 15 | 69.5 | 11.5 | 1.518 / 58.96 |  |
| 16 | -31.74 | 1 | air |  |
| 17 | infinity | 0.25 | 1.523 / 59.44 | plane plate |
| 18 | infinity | 2.5 | 1.549 / 69.92 | plane plate |
| 19 | infinity | 0.3 | 1.517 / 64.20 | plane plate |
| 20 | infinity | 11.56 | air |  |
| 21 | infinity | 0.7 | 1.517 / 64.20 | plane plate |
| 22 | infinity | 1 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.303 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
