# Zoom projection lens, 1.25 times

- lens: US6809877B2/embodiment-2
- source: US6809877B2
- example: Table 4, in text.md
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
| 1 | 83.2 | 0.651 | 0.457 | 0.824 | 0.037 |
| 2 | 83.2 | 0.457 | 0.308 | 0.646 | 0.557 |
| 3 | 83.2 | 0.417 | 0.339 | 0.51 | 0.702 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.801 | 0.212 | 1.77250 / 49.6 |  |
| 2 | 29.625 | 0.007 | air |  |
| 3 | 1.967 | 0.082 | 1.71300 / 53.9 |  |
| 4 | 0.883 | 0.448 | air |  |
| 5 | -2.1 | 0.063 | 1.80518 / 25.4 |  |
| 6 | 2.287 | d6 | air |  |
| 7 | -6.162 | 0.181 | 1.80400 / 46.6 |  |
| 8 | -1.962 | 0.007 | air |  |
| 9 | 2.991 | 0.206 | 1.80518 / 25.4 |  |
| 10 | -8.407 | d10 | air |  |
| 11 | -4.169 | 0.246 | 1.51633 / 64.1 |  |
| 12 | -0.848 | 0.061 | 1.51742 / 52.4 |  |
| 13 | -2.263 | d13 | air |  |
| 14 | 20.331 | 0.145 | 1.48749 / 70.2 |  |
| 15 | -2.318 | d15 | air |  |
| 16 | 2.285 | 0.043 | 1.58144 / 40.8 |  |
| 17 | 1.137 | 0.256 | air |  |
| 18 | -0.812 | 0.054 | 1.80518 / 25.4 |  |
| 19 | 2.354 | 0.351 | 1.61800 / 63.4 |  |
| 20 | -1.231 | 0.009 | air |  |
| 21 | 8.077 | 0.326 | 1.60311 / 60.6 |  |
| 22 | -1.645 | 0.009 | air |  |
| 23 | 2.907 | 0.238 | 1.83400 / 37.2 |  |
| 24 | -10.227 | 0.57 | air |  |
| 25 | infinity | 1.298 | 1.51680 / 64.2 |  |
| 26 | infinity | -0.00101515 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_1 | magnification | position 1 | -0.0118 |  | 7.1e-05 | printed | magnification at the wide-angle end in the text, times the zoom ratio in the table |
| m_2 | magnification | position 2 | -0.01416 |  | 8.5e-05 | printed | magnification at the wide-angle end in the text, times the zoom ratio in the table |
| m_3 | magnification | position 3 | -0.01475 |  | 8.8e-05 | printed | magnification at the wide-angle end in the text, times the zoom ratio in the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a focal length of 1 at the wide end. The unit is called mm
  here.
- The spaces are for a screen at a finite distance. The distance of 83.2 is not printed; it follows
  from the printed magnification of -0.0118 at the wide end. The printed zoom ratios and a steady
  image place follow for all positions. The focal length is close to 1 at the wide end.
- The table was read by an AI from the text of the patent and traced before it was taken.
