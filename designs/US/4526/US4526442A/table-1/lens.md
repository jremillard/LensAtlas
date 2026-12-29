# Projection television lens 116.5 mm f/1.0 with three plastic lenses and room for a mirror

- lens: US4526442A/table-1
- source: US4526442A
- example: Table I, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 116.5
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
| 1 | 201.04 | 16 | 1.492 / 57.1 | asphere |
| 2 | -6569.5 | 114 | air |  |
| 3 | 68.36 | 32.5 | 1.492 / 57.1 |  |
| 4 | -198.13 | 57.58 | air | asphere |
| 5 | -43.66 | 3 | 1.492 / 57.1 | asphere |
| 6 | -5397.88 | 0.2641114 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1.326 | -1.316E-07 | 8.734E-12 | -2.91E-15 | 1.959E-19 |
| 4 | -5.183 | 3.056E-07 | 6.813E-11 | -4.657E-14 | 8.216E-18 |
| 5 | -5.599 | -6.24E-06 | 1.576E-09 | 3.861E-13 | -4.809E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 116.5 | mm | 0.6 | printed | Table I in text.md |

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
