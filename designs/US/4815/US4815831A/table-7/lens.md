# Projection television lens corrected for color, with 5 lenses, f = 135 mm

- lens: US4815831A/table-7
- source: US4815831A
- example: Table VII, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 135.0
- f_number: 1.1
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
| 1 | -564.518 | 15 | 1.491 / 57.2 |  |
| 2 | -677.499 | 78.953 | air | asphere |
| 3 | 98.654 | 35.497 | 1.491 / 57.2 |  |
| 4 | -598.128 | 0.3 | air | asphere |
| 5 | 486.043 | 6 | 1.717 / 29.5 |  |
| 6 | 114.205 | 23.928 | air |  |
| 7 | 83.127 | 33.713 | 1.491 / 57.2 |  |
| 8 | -222.556 | 77.511 | air | asphere |
| 9 | -57.028 | 2.5 | 1.491 / 57.2 | asphere |
| 10 | infinity | 8.354359 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.01 | 5.94E-08 | 2.07E-12 | -2.57E-16 | 3.3E-20 |
| 4 | 0.01 | 1.76E-07 | -1.22E-11 | 6.98E-16 | -7.46E-20 |
| 8 | 0.01 | 1.51E-07 | 5.1E-11 | -1.19E-14 | 1.35E-18 |
| 9 | 0.01 | -9.41E-07 | 7.1E-10 | -2.74E-13 | 3.77E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 135 | mm | 0.96 | printed | Table VII in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The prints of this maker give the refractive index at the d line, but the printed focal length is
  the one for green light (e line, 546 nm), the main color of such a tube. With the index moved to
  the e line by the Abbe number (n + 0.24 (n - 1) / V) the calculated focal length is 135.3 mm. With
  the printed indices it is a little longer, that is the difference listed here.
- The table was read by an AI from the text of the patent and traced before it was taken.
