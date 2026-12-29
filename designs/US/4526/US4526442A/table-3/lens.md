# Projection television lens 116.6 mm f/1.0 with three plastic lenses and room for a mirror

- lens: US4526442A/table-3
- source: US4526442A
- example: Table III, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 116.6
- f_number: 1.0
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a projection television set, by U.S. Precision Lens. It enlarges the picture of a picture
tube onto a screen. The wide gap between the first and the second lens leaves room for a mirror that
folds the light by 90 degrees, so the set can be flat. All three lenses are of plastic. The table
runs from the screen to the tube.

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
| 1 | 201.71 | 16 | 1.492 / 57.1 | asphere |
| 2 | infinity | 114 | air |  |
| 3 | 68.84 | 32.5 | 1.492 / 57.1 | asphere |
| 4 | -196.58 | 58.85 | air | asphere |
| 5 | -44.84 | 3 | 1.492 / 57.1 | asphere |
| 6 | infinity | 0.2663976 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1.326 | -1.284E-07 | 7.793E-12 | -2.784E-15 | 1.84E-19 |
| 3 | 0.0001 | -2.543E-08 | 2.858E-12 | -4.865E-17 | -1.098E-19 |
| 4 | -5.183 | 2.749E-07 | 7.423E-11 | -4.456E-14 | 7.464E-18 |
| 5 | -5.599 | -5.975E-06 | 1.467E-09 | 3.204E-13 | -4.199E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 116.6 | mm | 0.6 | printed | Table III in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The f-number is given for a distant screen here. The patent says "measured from the short
  conjugate".
- The patent has 6 mm of air behind the last surface, up to the glass face of the tube (radiation
  shield L4). The glass itself is not printed.
- The folding mirror between the first and the second lens is left out.
- The calculated focal length is 0.47 % longer in all three tables. The printed one fits an index of
  1.494 at 546 nm, the green of the tube, instead of the printed 1.492 at 587.6 nm.
- The table was read by an AI from the text of the patent and traced before it was taken.
