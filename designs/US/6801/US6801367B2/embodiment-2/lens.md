# Zoom projection lens, 1.25 times

- lens: US6801367B2/embodiment-2
- source: US6801367B2
- example: Table 4, in text.md
- type: zoom projection lens
- elements: 17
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

| position | object distance | d9 | d15 | d17 | d20 | d22 |
|---|---|---|---|---|---|---|
| 1 | 74.37 | 0.549 | 0.685 | 0.581 | 0.031 | 0.397 |
| 2 | 74.37 | 0.402 | 0.554 | 0.474 | 0.226 | 0.588 |
| 3 | 74.37 | 0.263 | 0.37 | 0.446 | 0.501 | 0.664 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.176 | 0.618 | 1.56384 / 60.7 |  |
| 2 | 12.333 | 0.008 | air |  |
| 3 | 2.436 | 0.135 | 1.80400 / 46.6 |  |
| 4 | 1.444 | 0.555 | air |  |
| 5 | 1.978 | 0.094 | 1.80400 / 46.6 |  |
| 6 | 1.162 | 0.456 | air |  |
| 7 | -3.789 | 0.094 | 1.80518 / 25.4 |  |
| 8 | 1.014 | 0.431 | 1.83400 / 37.2 |  |
| 9 | 2.159 | d9 | air |  |
| 10 | 5.863 | 1.202 | 1.80100 / 35.0 |  |
| 11 | -2.966 | 0.008 | air |  |
| 12 | 2.046 | 0.47 | 1.80100 / 35.0 |  |
| 13 | 17.2 | 0.008 | air |  |
| 14 | 1.188 | 0.065 | 1.48749 / 70.2 |  |
| 15 | 0.861 | d15 | air |  |
| 16 | 22.412 | 0.065 | 1.69680 / 55.5 |  |
| 17 | 2.283 | d17 | air |  |
| 18 | 1.532 | 0.049 | 1.63854 / 55.4 |  |
| 19 | 1.015 | 0.237 | 1.52249 / 59.8 |  |
| 20 | -2.318 | d20 | air |  |
| 21 | 1.281 | 0.048 | 1.60562 / 43.7 |  |
| 22 | 0.912 | d22 | air |  |
| 23 | -1.02 | 0.059 | 1.84666 / 23.8 |  |
| 24 | 4.206 | 0.397 | 1.48749 / 70.2 |  |
| 25 | -1.195 | 0.008 | air |  |
| 26 | 5.481 | 0.52 | 1.56384 / 60.7 |  |
| 27 | -1.81 | 0.008 | air |  |
| 28 | 4.479 | 0.517 | 1.80400 / 46.6 |  |
| 29 | -21.449 | 0.575 | air |  |
| 30 | infinity | 1.464 | 1.51680 / 64.2 |  |
| 31 | infinity | -0.0009177909 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_1 | magnification | position 1 | -0.013 |  | 7.8e-05 | printed | magnification at the wide-angle end in the text, times the zoom ratio in the table |
| m_2 | magnification | position 2 | -0.01456 |  | 8.7e-05 | printed | magnification at the wide-angle end in the text, times the zoom ratio in the table |
| m_3 | magnification | position 3 | -0.01625 |  | 9.8e-05 | printed | magnification at the wide-angle end in the text, times the zoom ratio in the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a focal length of 1 at the wide end. The unit is called mm
  here.
- The text prints 0.122 for the thickness of surface 10. It must be 1.202: with it the printed zoom
  ratios 1.12 and 1.25 come out and the image stays in one place, as in the other lenses. With 0.122
  the image moves by 0.32 and the focal length is 1.10.
- The spaces are for a screen at a finite distance. The distance of 74.37 is not printed; it follows
  from the printed magnification of -0.013 at the wide end. The printed zoom ratios and a steady
  image place follow for all positions. The focal length is close to 1 at the wide end.
- The table was read by an AI from the text of the patent and traced before it was taken.
