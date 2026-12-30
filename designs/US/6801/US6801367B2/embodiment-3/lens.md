# Zoom projection lens, 1.3 times

- lens: US6801367B2/embodiment-3
- source: US6801367B2
- example: Table 7, in text.md
- type: zoom projection lens
- elements: 15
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

| position | object distance | d6 | d11 | d14 | d16 | d21 |
|---|---|---|---|---|---|---|
| 1 | 75.39 | 0.411 | 0.869 | 0.113 | 0.048 | 0.041 |
| 2 | 75.39 | 0.313 | 0.265 | 0.794 | 0.078 | 0.032 |
| 3 | 75.39 | 0.186 | 0.113 | 0.752 | 0.377 | 0.053 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.351 | 0.226 | 1.71300 / 53.9 |  |
| 2 | -227.505 | 0.006 | air |  |
| 3 | 2.674 | 0.071 | 1.49700 / 81.5 |  |
| 4 | 0.779 | 0.455 | air |  |
| 5 | -1.697 | 0.055 | 1.80518 / 25.4 |  |
| 6 | 2.288 | d6 | air |  |
| 7 | 440.723 | 0.055 | 1.84666 / 23.8 |  |
| 8 | 1.852 | 0.326 | 1.80610 / 40.9 |  |
| 9 | -2.198 | 0.093 | air |  |
| 10 | 3.281 | 0.205 | 1.84666 / 23.8 |  |
| 11 | -4 | d11 | air |  |
| 12 | -28.982 | 0.211 | 1.80610 / 40.9 |  |
| 13 | -1.403 | 0.053 | 1.68893 / 31.1 |  |
| 14 | -13.33 | d14 | air |  |
| 15 | -13.091 | 0.103 | 1.68893 / 31.1 |  |
| 16 | -2.037 | d16 | air |  |
| 17 | 1.344 | 0.038 | 1.51633 / 64.1 |  |
| 18 | 0.842 | 0.242 | air |  |
| 19 | -0.765 | 0.047 | 1.80518 / 25.4 |  |
| 20 | 1.505 | 0.361 | 1.62041 / 60.3 |  |
| 21 | -1.193 | d21 | air |  |
| 22 | 3.851 | 0.364 | 1.62041 / 60.3 |  |
| 23 | -1.644 | 0.006 | air |  |
| 24 | 2.884 | 0.236 | 1.71300 / 53.9 |  |
| 25 | -16.751 | 0.291 | air |  |
| 26 | infinity | 1.228 | 1.51680 / 64.2 |  |
| 27 | infinity | 0.002070954 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_1 | magnification | position 1 | -0.013 |  | 7.8e-05 | printed | magnification at the wide-angle end in the text, times the zoom ratio in the table |
| m_2 | magnification | position 2 | -0.01469 |  | 8.8e-05 | printed | magnification at the wide-angle end in the text, times the zoom ratio in the table |
| m_3 | magnification | position 3 | -0.0169 |  | 0.000101 | printed | magnification at the wide-angle end in the text, times the zoom ratio in the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a focal length of 1 at the wide end. The unit is called mm
  here.
- The spaces are for a screen at a finite distance. The distance of 75.39 is not printed; it follows
  from the printed magnification of -0.013 at the wide end. The printed zoom ratios and a steady
  image place follow for all positions. The focal length is close to 1 at the wide end.
- The table was read by an AI from the text of the patent and traced before it was taken.
