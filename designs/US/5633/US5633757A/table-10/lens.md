# Projection lens for a television tube, 89.894 mm, six lenses

- lens: US5633757A/table-10
- source: US5633757A
- example: Table X (embodiment 7), in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 89.894
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a projection television, by Goldstar (LG). It throws the picture of a one-color tube on a
screen of 60 to 70 inches. The strong second group is a cemented pair of glass, against the color
errors of the green tube; the other lenses are aspheric plastic. A cooling liquid stands between the
last lens and the tube. An extra weak plastic lens stands in front of the glass pair. The table runs
from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1195 from surface 1.
- Stop: surface 3.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 86 mm
  for drawings.
- Half field: 35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.40808 | 8 | 1.4915 / 57.9 | asphere |
| 2 | 106.54364 | 30.764695 | air | asphere |
| 3 | infinity | 0 | air | stop |
| 4 | -325.94296 | 7.251958 | 1.4915 / 57.9 | asphere |
| 5 | -220.18334 | 0.41565 | air | asphere |
| 6 | 70.38548 | 23.002122 | 1.58913 / 61.3 |  |
| 7 | -112.57873 | 4 | 1.75520 / 27.5 |  |
| 8 | -264.6104 | 14.595114 | air |  |
| 9 | 665.72211 | 8 | 1.4915 / 57.9 | asphere |
| 10 | -290.20531 | 32.470461 | air | asphere |
| 11 | -50 | 3.5 | 1.500 / 52.0 | asphere |
| 12 | -52 | 9 | 1.4392 | cooling liquid |
| 13 | infinity | 14.1 | 1.5399 | front plate of the tube |
| 14 | -350 | -0.35 | air | phosphor |

Materials are index / Abbe number; a number alone is the index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.882964 | -5.842E-08 | -4.0007E-10 | 6.434E-14 | -4.381E-19 |
| 2 | 3.331045 | -6.086E-08 | -4.104E-10 | 1.274E-13 | -1.052E-17 |
| 4 | -99.142385 | 1.126E-07 | 1.21E-10 | 1.978E-14 | -2.791E-18 |
| 5 | -2.29465 | 4.261E-08 | -3.628E-11 | -5.793E-15 | -2.079E-18 |
| 9 | -162.951939 | -1.796E-08 | 5.04E-11 | -9.532E-14 | 7.232E-17 |
| 10 | 8.798351 | 1.002E-06 | 6.651E-11 | 8.984E-14 | 3.255E-18 |
| 11 | 0.391387 | -3.605E-07 | -2E-10 | 5.406E-13 | -1.133E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 89.894 | mm | 0.36 | printed | Table XIII |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the last surface is negative: the best focus of the design lies a little in front
  of the inner face of the tube.
- The patent numbers the lens of the fifth group S12 and S13 and prints it at the end of the table,
  but the text and the figures put it between the first and the second group. Here it is surfaces 4
  and 5, and surfaces S4 to S11 of the patent are 6 to 13.
- With the printed numbers the outermost rays on the axis miss the focus by about 3 mm. An aspheric
  number is probably misprinted, but which one could not be proven.
- The focal length comes out 0.3 % longer than printed. The indices are for the d line, the printed
  value is probably for the green light of the tube.
- The patent says only that the F-number is below 1.05 and the half field over 35 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
