# Zoom projection lens, 1.27 times

- lens: US6768595B2/embodiment-3
- source: US6768595B2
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
| 1 | 57.48 | 0.335 | 0.333 | 0.088 | 0.246 |
| 2 | 57.48 | 0.258 | 0.205 | 0.172 | 0.366 |
| 3 | 57.48 | 0.193 | 0.041 | 0.256 | 0.512 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.399 | 0.186 | 1.51633 / 64.1 |  |
| 2 | -5.426 | 0.005 | air |  |
| 3 | 2.393 | 0.047 | 1.49700 / 81.5 |  |
| 4 | 0.733 | 0.342 | air |  |
| 5 | -1.099 | 0.044 | 1.60562 / 43.7 |  |
| 6 | 3.001 | d6 | air |  |
| 7 | -3.42 | 0.136 | 1.80400 / 46.6 |  |
| 8 | -1.247 | 0.006 | air |  |
| 9 | 1.237 | 0.147 | 1.83481 / 42.7 |  |
| 10 | 9.688 | 0.363 | air |  |
| 11 | -11.635 | 0.041 | 1.51633 / 64.1 |  |
| 12 | 1.609 | d12 | air |  |
| 13 | 1.24 | 0.03 | 1.83400 / 37.2 |  |
| 14 | 0.612 | 0.187 | 1.71300 / 53.9 |  |
| 15 | -3.182 | d15 | air |  |
| 16 | 2.545 | 0.03 | 1.78472 / 25.7 |  |
| 17 | 0.955 | d17 | air |  |
| 18 | -0.604 | 0.037 | 1.84666 / 23.8 |  |
| 19 | 4.172 | 0.229 | 1.62041 / 60.3 |  |
| 20 | -0.854 | 0.005 | air |  |
| 21 | -253.248 | 0.183 | 1.80400 / 46.6 |  |
| 22 | -1.341 | 0.005 | air |  |
| 23 | 2.083 | 0.162 | 1.84666 / 23.8 |  |
| 24 | -11.052 | 0.383 | air |  |
| 25 | infinity | 0.982 | 1.51680 / 64.2 |  |
| 26 | infinity | 0.006220464 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_1 | magnification | position 1 | -0.017 |  | 0.000102 | printed | magnification at the wide-angle end in the text, times the zoom ratio in the table |
| m_2 | magnification | position 2 | -0.01904 |  | 0.000114 | printed | magnification at the wide-angle end in the text, times the zoom ratio in the table |
| m_3 | magnification | position 3 | -0.02159 |  | 0.00013 | printed | magnification at the wide-angle end in the text, times the zoom ratio in the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a focal length of 1 at the wide end. The unit is called mm
  here.
- The spaces are for a screen at a finite distance. The distance of 57.48 is not printed; it follows
  from the printed magnification of -0.017 at the wide end. The printed zoom ratios and a steady
  image place follow for all positions. The focal length is close to 1 at the wide end.
- The table was read by an AI from the text of the patent and traced before it was taken.
