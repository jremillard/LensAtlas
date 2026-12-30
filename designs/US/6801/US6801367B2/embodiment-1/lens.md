# Zoom projection lens, 1.3 times

- lens: US6801367B2/embodiment-1
- source: US6801367B2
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

A zoom lens with six groups for projectors with light valves. The table runs from the screen to the
panel. The flat glass at the end stands for the color prism. By Fuji Photo Optical (Fujinon).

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

| position | object distance | d6 | d10 | d12 | d15 | d17 |
|---|---|---|---|---|---|---|
| 1 | 75.45 | 0.478 | 0.363 | 0.36 | 0.205 | 0.244 |
| 2 | 75.45 | 0.382 | 0.311 | 0.229 | 0.341 | 0.387 |
| 3 | 75.45 | 0.331 | 0.306 | 0.039 | 0.39 | 0.585 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.138 | 0.241 | 1.51633 / 64.1 |  |
| 2 | -9.327 | 0.005 | air |  |
| 3 | 2.208 | 0.049 | 1.56384 / 60.7 |  |
| 4 | 0.726 | 0.341 | air |  |
| 5 | -1.252 | 0.043 | 1.70154 / 41.2 |  |
| 6 | 2.066 | d6 | air |  |
| 7 | -6.567 | 0.151 | 1.80400 / 46.6 |  |
| 8 | -1.404 | 0.005 | air |  |
| 9 | 1.295 | 0.169 | 1.80400 / 46.6 |  |
| 10 | 9.921 | d10 | air |  |
| 11 | -12.408 | 0.039 | 1.48749 / 70.2 |  |
| 12 | 1.623 | d12 | air |  |
| 13 | 1.415 | 0.029 | 1.83400 / 37.2 |  |
| 14 | 0.652 | 0.21 | 1.71300 / 53.9 |  |
| 15 | -3.283 | d15 | air |  |
| 16 | 1.644 | 0.029 | 1.80518 / 25.4 |  |
| 17 | 0.916 | d17 | air |  |
| 18 | -0.655 | 0.042 | 1.84666 / 23.8 |  |
| 19 | 2.955 | 0.235 | 1.62041 / 60.3 |  |
| 20 | -0.974 | 0.006 | air |  |
| 21 | 19.189 | 0.188 | 1.71300 / 53.9 |  |
| 22 | -1.392 | 0.005 | air |  |
| 23 | 1.936 | 0.18 | 1.84666 / 23.8 |  |
| 24 | -16.786 | 0.313 | air |  |
| 25 | infinity | 0.979 | 1.51680 / 64.2 |  |
| 26 | infinity | 0.009020216 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_1 | magnification | position 1 | -0.013 |  | 7.8e-05 | printed | magnification at the wide-angle end in the text, times the zoom ratio in the table |
| m_2 | magnification | position 2 | -0.01495 |  | 9e-05 | printed | magnification at the wide-angle end in the text, times the zoom ratio in the table |
| m_3 | magnification | position 3 | -0.0169 |  | 0.000101 | printed | magnification at the wide-angle end in the text, times the zoom ratio in the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a focal length of 1 at the wide end. The unit is called mm
  here.
- The spaces are for a screen at a finite distance. The distance of 75.45 is not printed; it follows
  from the printed magnification of -0.013 at the wide end. The printed zoom ratios and a steady
  image place follow for all positions. The focal length is close to 1 at the wide end.
- The table was read by an AI from the text of the patent and traced before it was taken.
