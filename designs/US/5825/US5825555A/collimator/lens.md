# Collimator, 5 elements, 6 mm

- lens: US5825555A/collimator
- source: US5825555A
- example: Collimating lens (Table 2) in text.md
- type: collimator
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.635
- reading: AI

## Description

A collimator by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Beam projecting apparatus". It
has 5 elements with spherical surfaces only. The focal length is 6 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 635 nm.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.51455 / 64.1 | element 1 |
| 2 | infinity | 2.73 | air |  |
| 3 | -4.624 | 1.8 | 1.72623 / 54.7 | element 2 |
| 4 | -3.519 | 0.1 | air |  |
| 5 | -75.123 | 1.8 | 1.69065 / 53.2 | element 3 |
| 6 | -7.118 | 4.38 | air |  |
| 7 | -105.19 | 1.6 | 1.83928 / 23.9 | element 4 |
| 8 | 8.483 | 2.25 | 1.61586 / 63.4 | element 5 |
| 9 | -13.31 | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6 | mm | 0.024 | printed | Collimating lens (Table 2) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Indices are for 635 nm, Abbe numbers for the d line. Surfaces 1 and 2 are the window of the laser
  diode.
- The table begins at the laser. For parallel light at the exit the laser must be at the front face
  of the window (calculated, within 0.002 mm).
- The table was read by an AI from the text of the patent and traced before it was taken.
