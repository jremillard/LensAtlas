# Zoom projection lens, 1.23 times

- lens: US6809877B2/embodiment-3
- source: US6809877B2
- example: Table 7, in text.md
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
| 1 | 83.2 | 0.376 | 0.775 | 0.185 | 0.037 |
| 2 | 83.2 | 0.312 | 0.34 | 0.615 | 0.106 |
| 3 | 83.2 | 0.214 | 0.336 | 0.445 | 0.378 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.991 | 0.211 | 1.77250 / 49.6 |  |
| 2 | -253.569 | 0.007 | air |  |
| 3 | 2.16 | 0.082 | 1.49700 / 81.5 |  |
| 4 | 0.786 | 0.42 | air |  |
| 5 | -1.92 | 0.063 | 1.80810 / 22.8 |  |
| 6 | 2.14 | d6 | air |  |
| 7 | -2.055 | 0.181 | 1.83400 / 37.2 |  |
| 8 | -1.474 | 0.007 | air |  |
| 9 | 2.193 | 0.213 | 1.84666 / 23.8 |  |
| 10 | -5.103 | d10 | air |  |
| 11 | 7.502 | 0.176 | 1.58913 / 61.1 |  |
| 12 | -1.22 | 0.061 | 1.53172 / 48.8 |  |
| 13 | 26.69 | d13 | air |  |
| 14 | 12.626 | 0.137 | 1.58913 / 61.1 |  |
| 15 | -2.224 | d15 | air |  |
| 16 | 1.422 | 0.043 | 1.84666 / 23.8 |  |
| 17 | 0.949 | 0.238 | air |  |
| 18 | -0.699 | 0.054 | 1.84666 / 23.8 |  |
| 19 | 2.214 | 0.332 | 1.62041 / 60.3 |  |
| 20 | -1.055 | 0.007 | air |  |
| 21 | 7.52 | 0.328 | 1.69680 / 55.5 |  |
| 22 | -1.531 | 0.007 | air |  |
| 23 | 3.554 | 0.231 | 1.80518 / 25.4 |  |
| 24 | -6.081 | 0.487 | air |  |
| 25 | infinity | 1.298 | 1.51680 / 64.2 |  |
| 26 | infinity | -0.002767424 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_1 | magnification | position 1 | -0.0118 |  | 7.1e-05 | printed | magnification at the wide-angle end in the text, times the zoom ratio in the table |
| m_2 | magnification | position 2 | -0.01298 |  | 7.8e-05 | printed | magnification at the wide-angle end in the text, times the zoom ratio in the table |
| m_3 | magnification | position 3 | -0.014514 |  | 8.7e-05 | printed | magnification at the wide-angle end in the text, times the zoom ratio in the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a focal length of 1 at the wide end. The unit is called mm
  here.
- The spaces are for a screen at a finite distance. The distance of 83.2 is not printed; it follows
  from the printed magnification of -0.0118 at the wide end. The printed zoom ratios and a steady
  image place follow for all positions. The focal length is close to 1 at the wide end.
- The table was read by an AI from the text of the patent and traced before it was taken.
