# Projection television lens corrected for color, with 5 lenses, f = 122.2 mm

- lens: US4815831A/table-6
- source: US4815831A
- example: Table VI, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 122.2
- f_number: 1.2
- wavelength_um: 0.5876
- reading: AI

## Description

A fast lens for a projection television, by U.S. Precision Lens. It throws the picture of a small,
very bright picture tube onto a large screen; a set has three of them, for red, green and blue. Most
lenses are plastic with aspheric surfaces. One strong glass lens carries most of the power, so that
warmth hardly shifts the focus. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -257.878 | 8 | 1.491 / 57.2 |  |
| 2 | -331.047 | 81.171 | air | asphere |
| 3 | 92.782 | 22 | 1.491 / 57.2 |  |
| 4 | 25709.727 | 0.2 | air | asphere |
| 5 | 188.812 | 5.644 | 1.717 / 29.5 |  |
| 6 | 89.913 | 0.25 | air |  |
| 7 | 89.284 | 31.9 | 1.517 / 64.2 |  |
| 8 | -176.24 | 75.781 | air |  |
| 9 | -60.166 | 2.352 | 1.491 / 57.2 | asphere |
| 10 | infinity | 11.94339 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.01 | 1.28E-07 | 3.6E-12 | -3.84E-17 | -7.1E-21 | -2.34E-23 | 8.53E-27 |
| 4 | 0.01 | 2.07E-07 | 1.86E-11 | -6.34E-16 | 4.54E-19 | -1.23E-22 | 1.31E-26 |
| 9 | 1 | -1.71E-06 | 1.09E-09 | -5.41E-13 | 7.11E-17 | 4.66E-20 | -1.4E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 122.2 | mm | 0.489 | printed | Table VI in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The prints of this maker give the refractive index at the d line, but the printed focal length is
  the one for green light (e line, 546 nm), the main color of such a tube. With the index moved to
  the e line by the Abbe number (n + 0.24 (n - 1) / V) the calculated focal length is 122.2 mm. With
  the printed indices it is a little longer, that is the difference listed here.
- The table was read by an AI from the text of the patent and traced before it was taken.
