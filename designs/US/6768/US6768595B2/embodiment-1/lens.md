# Zoom projection lens, 1.25 times

- lens: US6768595B2/embodiment-1
- source: US6768595B2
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
| 1 | 70.2 | 0.208 | 0.303 | 0.082 | 0.245 |
| 2 | 70.2 | 0.154 | 0.19 | 0.168 | 0.327 |
| 3 | 70.2 | 0.112 | 0.065 | 0.25 | 0.413 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.663 | 0.118 | 1.77250 / 49.6 |  |
| 2 | -5.514 | 0.006 | air |  |
| 3 | 2.734 | 0.041 | 1.48749 / 70.2 |  |
| 4 | 0.688 | 0.305 | air |  |
| 5 | -0.953 | 0.04 | 1.64769 / 33.8 |  |
| 6 | 7.212 | d6 | air |  |
| 7 | -3.6 | 0.121 | 1.80610 / 40.9 |  |
| 8 | -1.171 | 0.006 | air |  |
| 9 | 1.094 | 0.153 | 1.83481 / 42.7 |  |
| 10 | -11.515 | 0.239 | air |  |
| 11 | -2.208 | 0.037 | 1.48749 / 70.2 |  |
| 12 | 1.075 | d12 | air |  |
| 13 | 1.005 | 0.026 | 1.83400 / 37.2 |  |
| 14 | 0.607 | 0.173 | 1.62041 / 60.3 |  |
| 15 | -2.285 | d15 | air |  |
| 16 | 1.536 | 0.026 | 1.84666 / 23.8 |  |
| 17 | 0.855 | d17 | air |  |
| 18 | -0.584 | 0.034 | 1.84666 / 23.8 |  |
| 19 | 3.613 | 0.242 | 1.60300 / 65.4 |  |
| 20 | -0.801 | 0.006 | air |  |
| 21 | 22.216 | 0.186 | 1.83481 / 42.7 |  |
| 22 | -1.36 | 0.006 | air |  |
| 23 | 2.345 | 0.146 | 1.84666 / 23.8 |  |
| 24 | -10.579 | 0.415 | air |  |
| 25 | infinity | 0.901 | 1.51680 / 64.2 |  |
| 26 | infinity | 0.0002891959 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_1 | magnification | position 1 | -0.014 |  | 8.4e-05 | printed | magnification at the wide-angle end in the text, times the zoom ratio in the table |
| m_2 | magnification | position 2 | -0.01568 |  | 9.4e-05 | printed | magnification at the wide-angle end in the text, times the zoom ratio in the table |
| m_3 | magnification | position 3 | -0.0175 |  | 0.000105 | printed | magnification at the wide-angle end in the text, times the zoom ratio in the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a focal length of 1 at the wide end. The unit is called mm
  here.
- The spaces are for a screen at a finite distance. The distance of 70.2 is not printed; it follows
  from the printed magnification of -0.014 at the wide end. The printed zoom ratios and a steady
  image place follow for all positions. The focal length is close to 1 at the wide end.
- The table was read by an AI from the text of the patent and traced before it was taken.
