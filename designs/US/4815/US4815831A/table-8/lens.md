# Projection television lens corrected for color, with 6 lenses, f = 121.7 mm

- lens: US4815831A/table-8
- source: US4815831A
- example: Table VIII, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 121.7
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
| 1 | -298.382 | 8 | 1.491 / 57.2 |  |
| 2 | -391.052 | 74.412 | air | asphere |
| 3 | 124.451 | 25.2 | 1.491 / 57.2 |  |
| 4 | -322.658 | 0.2 | air | asphere |
| 5 | 399.811 | 5.644 | 1.717 / 29.5 |  |
| 6 | 119.318 | 0.25 | air |  |
| 7 | 82.054 | 33.7 | 1.517 / 64.2 |  |
| 8 | -254.331 | 0.258 | air |  |
| 9 | -770.913 | 8 | 1.491 / 57.2 | asphere |
| 10 | -433.056 | 69.054 | air |  |
| 11 | -55.67 | 2.352 | 1.491 / 57.2 | asphere |
| 12 | infinity | 11.88343 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.63E-07 | -3.62E-12 | 1.01E-15 | 5.31E-19 | -6.83E-23 | -1.07E-26 |
| 4 | 0 | 1.09E-07 | 7.64E-12 | -2.9E-15 | 4.21E-19 | -9.56E-23 | 8.46E-27 |
| 9 | 0 | -7.45E-08 | -4.57E-11 | 5.67E-15 | -1.3E-18 | 1.87E-23 | 3.53E-26 |
| 11 | 0 | -1.44E-06 | 8.92E-10 | -4.66E-13 | 6.55E-17 | 4.01E-20 | -1.36E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 121.7 | mm | 0.487 | printed | Table VIII in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic constant K = 0.01 is printed for three of the four aspheric surfaces, and the text does
  not show for which. It is left out, because it changes nothing that can be seen.
- The prints of this maker give the refractive index at the d line, but the printed focal length is
  the one for green light (e line, 546 nm), the main color of such a tube. With the index moved to
  the e line by the Abbe number (n + 0.24 (n - 1) / V) the calculated focal length is 121.7 mm. With
  the printed indices it is a little longer, that is the difference listed here.
- The table was read by an AI from the text of the patent and traced before it was taken.
