# Projection television lens corrected for color, with 5 lenses, f = 134.4 mm

- lens: US4815831A/table-5
- source: US4815831A
- example: Table V, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 134.4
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
| 1 | 358.451 | 12.726 | 1.491 / 57.2 | asphere |
| 2 | 450.038 | 107.114 | air |  |
| 3 | 110.407 | 39.615 | 1.491 / 57.2 |  |
| 4 | -153.955 | 0.005 | air | asphere |
| 5 | -186.891 | 8.767 | 1.59 / 30.8 |  |
| 6 | 181.986 | 0.136 | air |  |
| 7 | 88.753 | 33.59 | 1.491 / 57.2 |  |
| 8 | -196.93 | 71.639 | air | asphere |
| 9 | -55.316 | 2.5 | 1.491 / 57.2 | asphere |
| 10 | infinity | 10.09225 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1.33 | -5.94E-08 | -1.21E-12 | -2.11E-16 | 3.21E-21 |
| 4 | -1 | 1.43E-07 | -1.69E-11 | -2.48E-16 | 1.58E-19 |
| 8 | -5.18 | 3.98E-08 | 5.14E-11 | -9.59E-15 | 5.04E-19 |
| 9 | -5.6 | -4.59E-06 | 1.83E-09 | -5.93E-13 | 5.13E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 134.4 | mm | 2.42 | printed | Table V in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The prints of this maker give the refractive index at the d line, but the printed focal length is
  the one for green light (e line, 546 nm), the main color of such a tube. With the index moved to
  the e line by the Abbe number (n + 0.24 (n - 1) / V) the calculated focal length is 136.1 mm. With
  the printed indices it is a little longer, that is the difference listed here.
- The table was read by an AI from the text of the patent and traced before it was taken.
