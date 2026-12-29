# Projection television lens corrected for color, with 5 lenses, f = 102.5 mm

- lens: US4815831A/table-1
- source: US4815831A
- example: Table I, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 102.5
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
| 1 | infinity | 9.104 | 1.491 / 57.2 |  |
| 2 | -451.3 | 122 | air | asphere |
| 3 | 68.335 | 23.923 | 1.491 / 57.2 |  |
| 4 | -971.62 | 2.115 | air | asphere |
| 5 | -3992.24 | 7 | 1.589 / 30.8 |  |
| 6 | 139.816 | 0.411 | air |  |
| 7 | 95.792 | 20 | 1.491 / 57.2 | asphere |
| 8 | -163.414 | 55.594 | air |  |
| 9 | -48.628 | 2 | 1.491 / 57.2 | asphere |
| 10 | infinity | 2.053275 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 1.33 | 1.14E-07 | -1.96E-11 | 4.67E-15 | -3.89E-19 |
| 4 | -0.01 | 3.68E-07 | 7.36E-11 | -1.95E-14 | 2.51E-18 |
| 7 | 0.01 | -1.32E-07 | -2.86E-11 | -4.22E-15 | -9.02E-19 |
| 9 | 0.01 | -4.16E-06 | 2.49E-09 | -6.84E-13 | 8.21E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 102.5 | mm | 1.23 | printed | Table I in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The prints of this maker give the refractive index at the d line, but the printed focal length is
  the one for green light (e line, 546 nm), the main color of such a tube. With the index moved to
  the e line by the Abbe number (n + 0.24 (n - 1) / V) the calculated focal length is 103.1 mm. With
  the printed indices it is a little longer, that is the difference listed here.
- The table was read by an AI from the text of the patent and traced before it was taken.
