# Projection lens for a television tube, 88.854 mm, six lenses

- lens: US5633757A/table-12
- source: US5633757A
- example: Table XII (embodiment 9), in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 88.854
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
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 85 mm
  for drawings.
- Half field: 35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.31297 | 8 | 1.4915 / 57.9 | asphere |
| 2 | 113.05977 | 26.860717 | air | asphere |
| 3 | infinity | 0 | air | stop |
| 4 | -97.69183 | 8 | 1.4915 / 57.9 | asphere |
| 5 | -97.51246 | 0.191678 | air | asphere |
| 6 | 74.19931 | 24.035511 | 1.6000 / 62.000 |  |
| 7 | -103.81774 | 3.5 | 1.6938 / 27.7 |  |
| 8 | -219.5759 | 15.829046 | air |  |
| 9 | -788.22253 | 8 | 1.4915 / 57.9 | asphere |
| 10 | -156.39496 | 34.087534 | air | asphere |
| 11 | -50 | 3.5 | 1.500 / 52.0 | asphere |
| 12 | -52 | 9 | 1.4392 | cooling liquid |
| 13 | infinity | 14.1 | 1.5399 | front plate of the tube |
| 14 | -350 | 0 | air | phosphor |

Materials are index / Abbe number; a number alone is the index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.979603 | -7.759E-08 | -3.76E-10 | 4.158E-14 | 5.735E-18 |
| 2 | 3.443852 | -5.298E-08 | -4.468E-10 | 1.225E-13 | -9.121E-18 |
| 4 | -2.028168 | -4.095E-08 | -1.209E-11 | -6.173E-14 | -2.029E-17 |
| 5 | -1.592399 | 1.854E-08 | -1.559E-10 | -2.062E-14 | -1.821E-17 |
| 9 | -1650.645354 | -1.206E-07 | 6.508E-10 | 1.161E-13 | -1.683E-16 |
| 10 | 6.43883 | 1.338E-06 | 2.611E-10 | 5.949E-13 | -2.854E-16 |
| 11 | 0.391387 | -3.605E-07 | -2E-10 | 5.406E-13 | -1.133E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 88.854 | mm | 0.36 | printed | Table XIII |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent numbers the lens of the fifth group S12 and S13 and prints it at the end of the table,
  but the text and the figures put it between the first and the second group. Here it is surfaces 4
  and 5, and surfaces S4 to S11 of the patent are 6 to 13.
- Surface S7 (9 here): the patent prints the radius 788.22253. With the minus sign the printed power
  of the third group (0.226) and the printed focal length come out, with plus neither does, so the
  sign is missing.
- The focal length comes out 0.3 % longer than printed. The indices are for the d line, the printed
  value is probably for the green light of the tube.
- The patent says only that the F-number is below 1.05 and the half field over 35 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
