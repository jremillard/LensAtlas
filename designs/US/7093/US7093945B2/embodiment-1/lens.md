# Endoscope camera objective with laser and infrared filters

- lens: US7093945B2/embodiment-1
- source: US7093945B2
- example: Numerical Data 1, in text.md
- type: endoscope objective
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A small lens for the chip camera in the tip of an endoscope, with several flat filters between the
lenses. By Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 10.4 from surface 1.
- Stop: not given in the text. Use surface 8. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 0.803.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.36 | 1.88300 / 40.78 |  |
| 2 | 0.8 | 0.52 | air |  |
| 3 | infinity | 0.03 | air |  |
| 4 | infinity | 0.4 | 1.52300 / 59.80 |  |
| 5 | infinity | 0.2 | air |  |
| 6 | 6.3219 | 1.7181 | 1.71300 / 53.84 |  |
| 7 | -1.8032 | 0.07 | air |  |
| 8 | infinity | 0.03 | air |  |
| 9 | infinity | 0.3 | 1.52300 / 59.89 |  |
| 10 | infinity | 0.03 | air |  |
| 11 | infinity | 0.3 | 1.52300 / 59.80 |  |
| 12 | infinity | 0.03 | air |  |
| 13 | infinity | 0.3 | 1.52300 / 59.89 |  |
| 14 | infinity | 0.03 | air |  |
| 15 | infinity | 0.15 | air |  |
| 16 | 2.1798 | 1.2 | 1.69680 / 55.53 |  |
| 17 | -1.3 | 0.26 | 1.84666 / 23.78 |  |
| 18 | -6.6799 | 0.1 | air |  |
| 19 | infinity | 0.03 | air |  |
| 20 | infinity | 0.3 | 1.52300 / 59.89 |  |
| 21 | infinity | 0.509 | air |  |
| 22 | infinity | 0.03 | air |  |
| 23 | infinity | 0.98 | 1.53172 / 48.91 |  |
| 24 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.847 | mm | 0.003 | printed | Numerical Data 1 |
| magnification | magnification |  | -0.0768 |  | 0.0006 | printed | Numerical Data 1: numerical apertures of the two sides |
| total_length | distance from surface 1 to surface 24 |  | 7.877 | mm | 0.001 | printed | Numerical Data 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text names several thin rings between the lenses as stops, among them surfaces 3, 8, 10, 12,
  15, 19 and 22, but not their openings.
- The second embodiment has the same numbers with other lens diameters.
- The table was read by an AI from the text of the patent and traced before it was taken.
