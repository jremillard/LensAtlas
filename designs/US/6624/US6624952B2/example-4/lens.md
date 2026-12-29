# Rear projection lens with a prism that folds the light, 13.10 mm F/2.8, example 4

- lens: US6624952B2/example-4
- source: US6624952B2
- example: Example 4, Tables 7 and 8, in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.1
- f_number: 2.8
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
| 1 | 252.90973 | 5 | 1.49140/57.82 | asphere |
| 2 | 46.74273 | 9.1964 | air | asphere |
| 3 | 67.97958 | 3 | 1.71300/53.94 |  |
| 4 | 34.16187 | 12.2918 | air |  |
| 5 | 124.40039 | 2.46 | 1.61800/63.39 |  |
| 6 | 31.48367 | 13.3662 | air |  |
| 7 | infinity | 55 | 1.51680/64.20 | prism that turns the light |
| 8 | infinity | 2 | air |  |
| 9 | 85.90401 | 11.0809 | 1.80518/25.43 |  |
| 10 | -364.95958 | 6.1995 | air |  |
| 11 | infinity | 22.0344 | air | stop |
| 12 | -65.69581 | 4.2909 | 1.49140/57.82 | asphere |
| 13 | -68.0137 | 0.5298 | air | asphere |
| 14 | 101.03827 | 14.0716 | 1.49310/83.58 |  |
| 15 | -25.5165 | 0.2 | air |  |
| 16 | -41.5863 | 2.5 | 1.80610/33.27 |  |
| 17 | 40.11972 | 0.0301 | 1.51400/42.83 |  |
| 18 | 40.11972 | 12.855 | 1.62041/60.29 |  |
| 19 | -57.10394 | 0.5 | air |  |
| 20 | 124.8293 | 7.056 | 1.58913/61.11 |  |
| 21 | -73.93155 | 11.6 | air |  |
| 22 | infinity | 0.3 | 1.51680/64.20 |  |
| 23 | infinity | 30 | 1.60942/63.20 |  |
| 24 | infinity | 2.6 | 1.51680/64.20 |  |
| 25 | infinity | 7.458374 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 14.0327 | 4.61E-06 | -1.42E-09 | 2.72E-14 | 1.75E-16 | -4.9E-20 |
| 2 | -4.89066 | 7.1E-06 | 1.47E-09 | -4.29E-12 | -1.12E-13 | 0 |
| 12 | 3.29686 | 6.22E-06 | -2.02E-08 | -1.02E-10 | -1.12E-13 | 0 |
| 13 | 4.05452 | 1.82E-05 | 1.19E-08 | -1.39E-10 | 2.43E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.1 | mm | 0.0524 | printed | Table 16 |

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
