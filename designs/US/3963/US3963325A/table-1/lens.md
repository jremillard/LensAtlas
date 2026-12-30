# Wide-angle lens, 6 elements, 100 mm

- lens: US3963325A/table-1
- source: US3963325A
- example: Table 1 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide angle lens". It has 6
elements with spherical surfaces only. The focal length is 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 227.78 | 7.14 | 1.51633 / 64.1 | element 1 |
| 2 | 44.46 | 28.92 | air |  |
| 3 | 128.22 | 11.83 | 1.8061 / 40.8 | element 2 |
| 4 | 14544.54 | 9.4 | air |  |
| 5 | 92.53 | 18.49 | 1.757 / 47.9 | element 3 |
| 6 | -137.95 | 8.74 | air |  |
| 7 | -81.74 | 8.23 | 1.80518 / 25.4 | element 4 |
| 8 | 88.4 | 5.94 | air |  |
| 9 | -97.45 | 9.09 | 1.757 / 47.9 | element 5 |
| 10 | -48.29 | 0.57 | air |  |
| 11 | 1008.3 | 11.37 | 1.7432 / 49.4 | element 6 |
| 12 | -200.02 | 107.0589 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radii 7 and 9 have a minus sign in claim 2 (-81.74 and -97.45), Table 1 lost it. The printed focal
  lengths, 100 of the lens, -100.46 of lens 1 and 64.31 of lenses 1 to 3, follow only with the minus
  signs.
- The table was read by an AI from the text of the patent and traced before it was taken.
