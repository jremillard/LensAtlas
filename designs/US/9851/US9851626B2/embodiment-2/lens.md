# Converter lens system, 3 elements

- lens: US9851626B2/embodiment-2
- source: US9851626B2
- example: Embodiment 2, in text.md
- type: teleconverter
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A converter lens system by Sony from the patent "Converter lens system". It has 3 elements with
spherical surfaces only.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of -37.7 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -230.536 | 2 | 1.581 / 40.9 |  |
| 2 | 37.875 | 0 | air |  |
| 3 | 37.875 | 19.3 | 1.805 / 39.6 |  |
| 4 | 22.43 | 0 | air |  |
| 5 | 22.43 | 9.75 | 1.581 / 40.9 |  |
| 6 | -102.792 | 12.676 | air |  |
| 7 | infinity | 1.63 | 1.517 / 64.2 | plane plate |
| 8 | infinity | 1.6 | 1.544 / 73.5 | plane plate |
| 9 | infinity | 0.4 | 1.564 / 51.3 | plane plate |
| 10 | infinity | 3 | air |  |
| 11 | infinity | 0.7 | 1.517 / 64.2 | plane plate |
| 12 | infinity | 1 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.1 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
