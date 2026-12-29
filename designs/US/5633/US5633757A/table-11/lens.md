# Projection lens for a television tube, 84.945 mm, six lenses

- lens: US5633757A/table-11
- source: US5633757A
- example: Table XI (embodiment 8), in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 84.945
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

- Object at a distance of 1096.257108 from surface 1.
- Stop: surface 3.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 81 mm
  for drawings.
- Half field: 35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.9019 | 8 | 1.4915 / 57.9 | asphere |
| 2 | 111.08697 | 33.169216 | air | asphere |
| 3 | infinity | 0 | air | stop |
| 4 | -114.4248 | 6 | 1.4915 / 57.9 | asphere |
| 5 | -119.39778 | 1.478004 | air | asphere |
| 6 | 67.95746 | 20.332182 | 1.6000 / 62.0 |  |
| 7 | -119.65643 | 3.5 | 1.64648 / 29.4 |  |
| 8 | -292.7793 | 15.020598 | air |  |
| 9 | 489.82938 | 8 | 1.4915 / 57.9 | asphere |
| 10 | -193.21574 | 33 | air | asphere |
| 11 | -50 | 3.5 | 1.500 / 52.0 | asphere |
| 12 | -52 | 9 | 1.4392 | cooling liquid |
| 13 | infinity | 14.1 | 1.5399 | front plate of the tube |
| 14 | -350 | -0.35 | air | phosphor |

Materials are index / Abbe number; a number alone is the index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.806323 | -3.777E-08 | -3.712E-10 | 5.264E-14 | 6.079E-18 |
| 2 | 3.278113 | -7.632E-10 | -4.493E-10 | 1.08E-13 | -9.151E-18 |
| 4 | -2.063868 | -4.495E-08 | -6.479E-11 | -5.953E-14 | -6.089E-18 |
| 5 | -1.655792 | -8.561E-10 | -1.072E-10 | -1.307E-14 | -1.48E-17 |
| 9 | -27.86604 | 2.701E-09 | 7.241E-10 | 1.455E-13 | -1.516E-16 |
| 10 | 2.923127 | 1.398E-06 | 2.932E-10 | 6.441E-13 | -1.491E-16 |
| 11 | 0.391387 | -3.605E-07 | -2E-10 | 5.406E-13 | -1.133E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 84.945 | mm | 0.34 | printed | Table XIII |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the last surface is negative: the best focus of the design lies a little in front
  of the inner face of the tube.
- The patent numbers the lens of the fifth group S12 and S13 and prints it at the end of the table,
  but the text and the figures put it between the first and the second group. Here it is surfaces 4
  and 5, and surfaces S4 to S11 of the patent are 6 to 13.
- The focal length comes out 0.3 % longer than printed. The indices are for the d line, the printed
  value is probably for the green light of the tube.
- The patent says only that the F-number is below 1.05 and the half field over 35 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
