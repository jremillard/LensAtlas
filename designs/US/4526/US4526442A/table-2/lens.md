# Projection television lens 117.4 mm f/1.0 with three plastic lenses and room for a mirror

- lens: US4526442A/table-2
- source: US4526442A
- example: Table II, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 117.4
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
| 1 | 167.81 | 16 | 1.492 / 57.1 |  |
| 2 | 1230.59 | 114 | air | asphere |
| 3 | 68.56 | 30.69 | 1.492 / 57.1 |  |
| 4 | -207.25 | 58.65 | air | asphere |
| 5 | -47.89 | 3 | 1.492 / 57.1 | asphere |
| 6 | infinity | 0.1057456 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1 | 1.194E-07 | -1.066E-11 | 2.273E-15 | -7.673E-20 |
| 4 | -1 | 3.971E-07 | 2.482E-11 | -2.71E-14 | 4.807E-18 |
| 5 | -1 | 1.488E-06 | -1.112E-09 | 1.395E-12 | -6.276E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 117.4 | mm | 0.6 | printed | Table II in text.md |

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
