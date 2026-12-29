# Rear projection lens with a prism that folds the light, 13.08 mm F/2.5, example 6

- lens: US6624952B2/example-6
- source: US6624952B2
- example: Example 6, Tables 12 and 13, in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.0833
- f_number: 2.5
- half_field_deg: 50.44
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
- Half field: 50.44 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 226.43953 | 4.5934 | 1.52200/52.20 | asphere |
| 2 | 47.14913 | 8.987 | air | asphere |
| 3 | 77.49715 | 3 | 1.74350/49.24 |  |
| 4 | 34.93511 | 15.2138 | air |  |
| 5 | -576.25105 | 2.4645 | 1.57250/57.54 |  |
| 6 | 32.18798 | 13.6355 | air |  |
| 7 | infinity | 47.3021 | 1.51680/64.20 | prism that turns the light |
| 8 | infinity | 1.9875 | air |  |
| 9 | 53.67744 | 7.0676 | 1.74000/31.72 |  |
| 10 | -300.00813 | 20.5582 | air |  |
| 11 | infinity | 2.8726 | air | stop |
| 12 | -22.8673 | 7.7983 | 1.52200/52.20 | asphere |
| 13 | -25.80086 | 4.30704 | air | asphere |
| 14 | 87.78013 | 10.0695 | 1.49310/83.58 |  |
| 15 | -24.56867 | 0.2 | air |  |
| 16 | -64.35401 | 3 | 1.75690/31.79 |  |
| 17 | 29.33747 | 0.0301 | 1.51400/42.83 |  |
| 18 | 29.33747 | 6.9538 | 1.48749/70.44 |  |
| 19 | 539.91599 | 3.5 | air |  |
| 20 | 391.75435 | 5.1013 | 1.62337/57.03 |  |
| 21 | -47.92392 | 5 | air |  |
| 22 | infinity | 1.3 | 1.51680/64.20 |  |
| 23 | infinity | 28.7 | air |  |
| 24 | 59.15935 | 4.68 | 1.60944/63.18 |  |
| 25 | infinity | 4.33 | air |  |
| 26 | infinity | 1.2 | 1.51680/64.20 |  |
| 27 | infinity | -0.1045439 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -8.12318 | 4.68114E-06 | -1.53772E-09 | 3.01414E-13 | 5.18964E-17 | -3.40095E-20 |
| 2 | -4.48402 | 6.18262E-06 | 1.18789E-10 | -1.6198E-12 | -6.3352E-16 | 4.5496E-19 |
| 12 | -0.60375 | 2.34424E-06 | 9.33724E-08 | 9.47898E-11 | -1.23149E-12 | 3.8781E-15 |
| 13 | -0.78885 | 1.99132E-05 | 6.4904E-08 | 2.62754E-10 | -5.9866E-13 | 1.19404E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.0833 | mm | 0.0523 | printed | Table 16 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The picture of a far screen falls on the last surface; for a screen at the real distance it lies
  just behind it.
- The largest angle of view is printed as 50.44 degrees. The chip is not centered on the axis, so
  this is the angle on one side.
- The letter epsilon of the patent is 1 + K; K here is epsilon - 1.
- Example 5 is not listed: there the front lens unit and the prism are tilted a little against the
  rear unit.
- The distance from the screen is not printed. The last thickness is calculated for a far screen.
- The table was read by an AI from the text of the patent and traced before it was taken.
