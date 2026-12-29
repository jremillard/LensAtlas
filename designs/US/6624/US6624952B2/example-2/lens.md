# Rear projection lens with a prism that folds the light, 13.24 mm F/2.5, example 2

- lens: US6624952B2/example-2
- source: US6624952B2
- example: Example 2, Tables 3 and 4, in text.md
- type: projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.24
- f_number: 2.5
- half_field_deg: 50.62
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
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.62 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.48363 | 5 | 1.71300/53.93 |  |
| 2 | 45.53334 | 16.6455 | air |  |
| 3 | 85.56743 | 4.2 | 1.71300/53.93 |  |
| 4 | 34.62236 | 12.4373 | air |  |
| 5 | infinity | 5.6 | 1.49300/58.34 | asphere |
| 6 | 43.44115 | 21.7816 | air | asphere |
| 7 | infinity | 70 | 1.51680/64.20 | prism that turns the light |
| 8 | infinity | 2.8585 | air |  |
| 9 | -263.50494 | 10 | 1.74400/44.93 |  |
| 10 | -84.41499 | 0.1 | air |  |
| 11 | 43.87893 | 4.8899 | 1.74400/44.93 |  |
| 12 | 106.34112 | 20.1236 | air |  |
| 13 | infinity | 16.3002 | air | stop |
| 14 | -25.19628 | 5 | 1.49300/58.34 |  |
| 15 | -28.55819 | 0.1 | air | asphere |
| 16 | -140.89722 | 6.8927 | 1.49310/83.58 |  |
| 17 | -24.11536 | 0.1 | air |  |
| 18 | -56.50237 | 7.3511 | 1.48749/70.44 |  |
| 19 | -21.95444 | 3 | 1.80518/25.43 |  |
| 20 | 96.28707 | 1.1447 | air |  |
| 21 | 103.8372 | 10 | 1.49310/83.58 |  |
| 22 | -35.9746 | 0.1 | air |  |
| 23 | 198.39144 | 6.6617 | 1.80518/25.43 |  |
| 24 | -67.14422 | 2.52 | air |  |
| 25 | infinity | 30 | 1.62041/60.29 |  |
| 26 | infinity | 8.796353 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | 2.28136E-05 | -3.29055E-08 | 3.33793E-11 | -2.12345E-14 | 6.13134E-18 |
| 6 | 0 | 1.86529E-05 | -3.22858E-08 | 1.46371E-11 | -1.47111E-14 | 0 |
| 15 | 0 | 1.72213E-05 | 1.65336E-08 | -4.44824E-12 | -1.47111E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.24 | mm | 0.053 | printed | Table 16 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The largest angle of view is printed as 50.62 degrees. The chip is not centered on the axis, so
  this is the angle on one side.
- The letter epsilon of the patent is 1 + K; K here is epsilon - 1.
- Example 5 is not listed: there the front lens unit and the prism are tilted a little against the
  rear unit.
- The distance from the screen is not printed. The last thickness is calculated for a far screen.
- The table was read by an AI from the text of the patent and traced before it was taken.
