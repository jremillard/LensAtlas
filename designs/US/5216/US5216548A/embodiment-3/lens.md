# Lens for a handheld scanner, 4 elements, 24.8 mm

- lens: US5216548A/embodiment-3
- source: US5216548A
- example: Table 3 in text.md
- type: scanner lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.801
- wavelength_um: 0.5876
- reading: AI

## Description

A scanner lens by Industrial Technology Research Institute from the patent "Compound lens system".
It has 4 elements with spherical surfaces only. The focal length is 24.801 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 4.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.18 | 2.97 | 1.743 / 49.3 | element 1 |
| 2 | 50.78 | 0.154 | air |  |
| 3 | -116.68 | 1.723 | 1.728 / 28.5 | element 2 |
| 4 | 20.26 | 0.295 | air |  |
| 5 | -21.61 | 0.8 | 1.581 / 40.7 | element 3 |
| 6 | 9.26 | 0.7 | air |  |
| 7 | 19 | 1.464 | 1.835 / 42.7 | element 4 |
| 8 | -16.6 | 19.73129 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f1 | focal length of the first lens, printed as f1 / f4, times the calculated f4 | surfaces 1 to 2 alone | 14.64 | mm | 0.176 | printed | ratio 1.354 behind table 3 |
| f123 | focal length of the first three lenses, printed as f123 / f4, times the calculated f4 | surfaces 1 to 6 alone | -28.761 | mm | 0.345 | printed | ratio -2.66 behind table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length of the whole lens, no F-number, magnification or stop, only
  ratios of focal lengths and radii. It says that the printed object is 128 mm wide, which
  "corresponds to a viewing angle of 28°".
- The table was read by an AI from the text of the patent and traced before it was taken.
