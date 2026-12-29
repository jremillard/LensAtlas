# Projection television lens corrected for color, with 5 lenses, f = 105.6 mm

- lens: US4815831A/table-2
- source: US4815831A
- example: Table II, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 105.6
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
| 1 | infinity | 11.5 | 1.491 / 57.2 |  |
| 2 | -387.566 | 117.12 | air | asphere |
| 3 | 68.24 | 32.24 | 1.491 / 57.2 |  |
| 4 | -282.458 | 6.244 | air | asphere |
| 5 | -153.14 | 5 | 1.589 / 30.8 |  |
| 6 | infinity | 0.1 | air |  |
| 7 | 146.416 | 16 | 1.491 / 57.2 | asphere |
| 8 | -150.107 | 47.518 | air |  |
| 9 | -48.836 | 2 | 1.491 / 57.2 | asphere |
| 10 | infinity | 4.758716 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 1.33 | 1.24E-07 | -2.17E-11 | 5.45E-15 | -4.51E-19 |
| 4 | -0.01 | 2.9E-07 | 7.47E-11 | -2.33E-14 | 3.49E-19 |
| 7 | 0.01 | -5.63E-08 | -1.95E-11 | -1.23E-14 | -1.1E-18 |
| 9 | 0.01 | -3.78E-06 | 1.51E-09 | 7.12E-15 | -4.59E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 105.6 | mm | 1.24 | printed | Table II in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The prints of this maker give the refractive index at the d line, but the printed focal length is
  the one for green light (e line, 546 nm), the main color of such a tube. With the index moved to
  the e line by the Abbe number (n + 0.24 (n - 1) / V) the calculated focal length is 106.2 mm. With
  the printed indices it is a little longer, that is the difference listed here.
- The table was read by an AI from the text of the patent and traced before it was taken.
