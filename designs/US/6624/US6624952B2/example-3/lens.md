# Rear projection lens with a prism that folds the light, 13.13 mm F/2.4, example 3

- lens: US6624952B2/example-3
- source: US6624952B2
- example: Example 3, Tables 5 and 6, in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.126
- f_number: 2.4
- half_field_deg: 50.0
- wavelength_um: 0.5876
- reading: AI

## Description

A very wide lens for a thin rear projection television, by Minolta. A big prism between the front
and the rear lenses turns the light to the side, so that the set can be flat. A second prism joins
or separates the light at the chip.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 235.02315 | 5.2644 | 1.49140/57.82 | asphere |
| 2 | 44.22783 | 10.2816 | air | asphere |
| 3 | 56.0469 | 3 | 1.71700/47.86 |  |
| 4 | 32.14804 | 13.0368 | air |  |
| 5 | 227.07816 | 2.46 | 1.60729/59.48 |  |
| 6 | 28.47818 | 12.5773 | air |  |
| 7 | infinity | 55 | 1.51680/64.20 | prism that turns the light |
| 8 | infinity | 2 | air |  |
| 9 | 57.85397 | 12 | 1.74000/28.26 |  |
| 10 | -195.48217 | 2.6193 | air |  |
| 11 | infinity | 21.2399 | air | stop |
| 12 | -90.74771 | 2.5031 | 1.49140/57.82 | asphere |
| 13 | -93.2943 | 1.03 | air | asphere |
| 14 | 72.33849 | 11.2064 | 1.49310/83.58 |  |
| 15 | -28.32637 | 0.2 | air |  |
| 16 | -46.04868 | 2.8 | 1.80518/25.43 |  |
| 17 | 35.04837 | 0.0301 | 1.51400/42.83 |  |
| 18 | 35.04837 | 13.9716 | 1.51680/64.20 |  |
| 19 | -49.49406 | 6.1349 | air |  |
| 20 | 102.6712 | 5.9907 | 1.74000/31.72 |  |
| 21 | -102.68094 | 3.5 | air |  |
| 22 | infinity | 0.3 | 1.51680/64.20 |  |
| 23 | infinity | 29.5 | 1.67790/53.38 |  |
| 24 | infinity | 2.6 | 1.51680/64.20 |  |
| 25 | infinity | 6.863861 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.4638 | 4.79852E-06 | -1.81462E-09 | 2.59057E-13 | 1.0365E-16 | -3.76804E-20 |
| 2 | -5.97137 | 9.50835E-06 | -1.31973E-09 | -3.86301E-12 | 2.07344E-15 | -3.77595E-19 |
| 12 | 21.3547 | 4.81036E-06 | -2.79251E-08 | -9.65357E-11 | 1.5701E-13 | 0 |
| 13 | 1.64561 | 1.37014E-05 | -1.54358E-08 | -1.05918E-10 | 2.5458E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.126 | mm | 0.0525 | printed | Table 16 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints a second set of distances for a 40 inch screen; here it is the one for 50
  inches.
- The largest angle of view is printed as 50 degrees. The chip is not centered on the axis, so this
  is the angle on one side.
- The letter epsilon of the patent is 1 + K; K here is epsilon - 1.
- Example 5 is not listed: there the front lens unit and the prism are tilted a little against the
  rear unit.
- The distance from the screen is not printed. The last thickness is calculated for a far screen.
- The table was read by an AI from the text of the patent and traced before it was taken.
