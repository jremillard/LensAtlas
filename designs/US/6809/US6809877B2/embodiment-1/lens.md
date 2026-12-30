# Zoom projection lens, 1.27 times

- lens: US6809877B2/embodiment-1
- source: US6809877B2
- example: Table 1, in text.md
- type: zoom projection lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for projectors with light valves. The table runs from the screen to the panel. The flat
glass at the end stands for the color prism. By Fuji Photo Optical (Fujinon).

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d6 | d10 | d13 | d15 |
|---|---|---|---|---|---|
| 1 | 83.25 | 0.538 | 0.453 | 0.711 | 0.037 |
| 2 | 83.25 | 0.419 | 0.223 | 0.841 | 0.256 |
| 3 | 83.25 | 0.31 | 0.169 | 0.726 | 0.535 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.87 | 0.23 | 1.77250 / 49.6 |  |
| 2 | -194.005 | 0.007 | air |  |
| 3 | 2.816 | 0.082 | 1.49700 / 81.5 |  |
| 4 | 0.831 | 0.449 | air |  |
| 5 | -1.96 | 0.063 | 1.80518 / 25.4 |  |
| 6 | 2.113 | d6 | air |  |
| 7 | -8.948 | 0.181 | 1.83400 / 37.2 |  |
| 8 | -2.055 | 0.007 | air |  |
| 9 | 4.377 | 0.288 | 1.80518 / 25.4 |  |
| 10 | -5.214 | d10 | air |  |
| 11 | -5.406 | 0.221 | 1.56384 / 60.7 |  |
| 12 | -1.111 | 0.061 | 1.51742 / 52.4 |  |
| 13 | -3.004 | d13 | air |  |
| 14 | 9.745 | 0.17 | 1.48749 / 70.2 |  |
| 15 | -1.733 | d15 | air |  |
| 16 | 1.499 | 0.043 | 1.54814 / 45.8 |  |
| 17 | 0.902 | 0.27 | air |  |
| 18 | -0.764 | 0.054 | 1.80518 / 25.4 |  |
| 19 | 1.919 | 0.379 | 1.61800 / 63.4 |  |
| 20 | -1.175 | 0.009 | air |  |
| 21 | 4.782 | 0.377 | 1.61800 / 63.4 |  |
| 22 | -1.605 | 0.009 | air |  |
| 23 | 4.237 | 0.203 | 1.80518 / 25.4 |  |
| 24 | -9.346 | 0.57 | air |  |
| 25 | infinity | 1.297 | 1.51680 / 64.2 |  |
| 26 | infinity | 0.0009727056 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_1 | magnification | position 1 | -0.0118 |  | 7.1e-05 | printed | magnification at the wide-angle end in the text, times the zoom ratio in the table |
| m_2 | magnification | position 2 | -0.013334 |  | 8e-05 | printed | magnification at the wide-angle end in the text, times the zoom ratio in the table |
| m_3 | magnification | position 3 | -0.014986 |  | 9e-05 | printed | magnification at the wide-angle end in the text, times the zoom ratio in the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a focal length of 1 at the wide end. The unit is called mm
  here.
- The spaces are for a screen at a finite distance. The distance of 83.25 is not printed; it follows
  from the printed magnification of -0.0118 at the wide end. The printed zoom ratios and a steady
  image place follow for all positions. The focal length is close to 1 at the wide end.
- The table was read by an AI from the text of the patent and traced before it was taken.
