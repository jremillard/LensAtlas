# Rear projection lens with a prism that folds the light, 13.36 mm F/2.5, example 7

- lens: US6624952B2/example-7
- source: US6624952B2
- example: Example 7, Tables 14 and 15, in text.md
- type: projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.3572
- f_number: 2.5
- half_field_deg: 50.32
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
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.32 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.07726 | 5 | 1.75450/51.57 |  |
| 2 | 40.82868 | 11.0719 | air |  |
| 3 | 67.43961 | 5 | 1.75450/51.57 |  |
| 4 | 31.99144 | 11.3907 | air |  |
| 5 | 149.13687 | 5 | 1.49300/58.34 | asphere |
| 6 | 29.0862 | 11 | air | asphere |
| 7 | infinity | 60 | 1.51680/64.20 | prism that turns the light |
| 8 | infinity | 6 | air |  |
| 9 | -353.78193 | 8.8647 | 1.85/40.04 |  |
| 10 | 51.36534 | 1.9992 | air |  |
| 11 | 119.32491 | 4.6297 | 1.54072/47.20 |  |
| 12 | -76.29051 | 0.1 | air |  |
| 13 | 36.70448 | 9.9331 | 1.80518/25.43 |  |
| 14 | -1019.09789 | 17.9592 | air |  |
| 15 | infinity | 1.6196 | air | stop |
| 16 | -33.93368 | 3 | 1.80518/25.43 |  |
| 17 | 30.40619 | 0.03 | 1.51400/42.83 |  |
| 18 | 30.40619 | 3 | 1.51680/64.20 |  |
| 19 | 165.81411 | 0.1 | air |  |
| 20 | 45.09654 | 10 | 1.49300/58.34 | asphere |
| 21 | -43.44632 | 3.5965 | air | asphere |
| 22 | -14442.51878 | 9 | 1.49310/83.58 |  |
| 23 | -25.91728 | 46 | air |  |
| 24 | 57.58558 | 5 | 1.62041/60.29 |  |
| 25 | infinity | 5.814731 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | 1.3402E-05 | -1.86749E-08 | 1.3549E-11 | -5.56518E-15 | 0 |
| 6 | -0.68337622 | 7.42671E-06 | -2.12232E-08 | -7.90765E-12 | 2.31146E-14 | -1.17501E-17 |
| 20 | 0 | 4.15417E-06 | 2.3579E-08 | -3.96264E-11 | 5.78079E-14 | 0 |
| 21 | 0 | 1.89816E-05 | 3.64673E-08 | 3.84976E-11 | -7.01516E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.3572 | mm | 0.0534 | printed | Table 16 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The largest angle of view is printed as 50.32 degrees. The chip is not centered on the axis, so
  this is the angle on one side.
- The letter epsilon of the patent is 1 + K; K here is epsilon - 1.
- Example 5 is not listed: there the front lens unit and the prism are tilted a little against the
  rear unit.
- The distance from the screen is not printed. The last thickness is calculated for a far screen.
- The table was read by an AI from the text of the patent and traced before it was taken.
