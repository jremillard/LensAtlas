# Zoom projection lens, 1.3 times

- lens: US6768595B2/embodiment-2
- source: US6768595B2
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

A small zoom lens with five groups for projectors with light valves. The table runs from the screen
to the panel. The flat glass at the end stands for the color prism. By Fuji Photo Optical (Fujinon).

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

| position | object distance | d6 | d12 | d15 | d17 |
|---|---|---|---|---|---|
| 1 | 98.53 | 0.469 | 0.386 | 0.147 | 0.306 |
| 2 | 98.53 | 0.398 | 0.266 | 0.213 | 0.432 |
| 3 | 98.53 | 0.331 | 0.072 | 0.278 | 0.626 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.255 | 0.255 | 1.51633 / 64.1 |  |
| 2 | -12.731 | 0.006 | air |  |
| 3 | 1.831 | 0.053 | 1.58913 / 61.1 |  |
| 4 | 0.74 | 0.35 | air |  |
| 5 | -1.515 | 0.046 | 1.72342 / 38.0 |  |
| 6 | 1.784 | d6 | air |  |
| 7 | -4.838 | 0.148 | 1.88300 / 40.8 |  |
| 8 | -1.574 | 0.006 | air |  |
| 9 | 1.349 | 0.179 | 1.83481 / 42.7 |  |
| 10 | 30.617 | 0.307 | air |  |
| 11 | -10.274 | 0.042 | 1.48749 / 70.2 |  |
| 12 | 1.378 | d12 | air |  |
| 13 | 1.236 | 0.031 | 1.83400 / 37.2 |  |
| 14 | 0.623 | 0.232 | 1.71300 / 53.9 |  |
| 15 | -3.246 | d15 | air |  |
| 16 | 1.365 | 0.031 | 1.80518 / 25.4 |  |
| 17 | 0.832 | d17 | air |  |
| 18 | -0.706 | 0.045 | 1.84666 / 23.8 |  |
| 19 | 2.437 | 0.261 | 1.60300 / 65.4 |  |
| 20 | -1.037 | 0.006 | air |  |
| 21 | 6.626 | 0.209 | 1.80400 / 46.6 |  |
| 22 | -1.686 | 0.006 | air |  |
| 23 | 2.398 | 0.185 | 1.84666 / 23.8 |  |
| 24 | -17.51 | 0.334 | air |  |
| 25 | infinity | 1.047 | 1.51680 / 64.2 |  |
| 26 | infinity | -0.01110296 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_1 | magnification | position 1 | -0.01 |  | 6e-05 | printed | magnification at the wide-angle end in the text, times the zoom ratio in the table |
| m_2 | magnification | position 2 | -0.0112 |  | 6.7e-05 | printed | magnification at the wide-angle end in the text, times the zoom ratio in the table |
| m_3 | magnification | position 3 | -0.013 |  | 7.8e-05 | printed | magnification at the wide-angle end in the text, times the zoom ratio in the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a focal length of 1 at the wide end. The unit is called mm
  here.
- The spaces are for a screen at a finite distance. The distance of 98.53 is not printed; it follows
  from the printed magnification of -0.01 at the wide end. The printed zoom ratios and a steady
  image place follow for all positions. The focal length is close to 1 at the wide end.
- The table was read by an AI from the text of the patent and traced before it was taken.
