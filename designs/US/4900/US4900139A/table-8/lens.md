# Projection television lens with a thin correction lens, 6 lenses, f = 96.87 mm

- lens: US4900139A/table-8
- source: US4900139A
- example: Table VIII, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- f_number: 1.2
- half_field_deg: 29.0
- wavelength_um: 0.5876
- reading: AI

## Description

A fast lens for a projection television, by U.S. Precision Lens. It throws the picture of a small,
very bright picture tube onto a large screen; a set has three of them, for red, green and blue. Most
lenses are plastic with aspheric surfaces. One strong glass lens carries most of the power, so that
warmth hardly shifts the focus. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 6.2 behind surface 5, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d10 |
|---|---|---|
| 1 | 96.87 | 45.21 |
| 2 | 95.96 | 46.12 |
| 3 | 98.07 | 44.05 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.527 | 14 | 1.491 / 57.2 | asphere |
| 2 | 380.482 | 14.45 | air | asphere |
| 3 | -116.43 | 4.5 | 1.62 / 36.4 |  |
| 4 | 93.704 | 0.1 | air |  |
| 5 | 93.126 | 31 | 1.517 / 64.2 |  |
| 6 | -93.126 | 0.2 | air |  |
| 7 | 73.005 | 20 | 1.517 / 64.2 |  |
| 8 | -7708.286 | 16.87 | air |  |
| 9 | -94.045 | 8 | 1.491 / 57.2 | asphere |
| 10 | -83.071 | d10 | air | asphere |
| 11 | -53.241 | 5.75 | 1.62 / 36.4 |  |
| 12 | -130 | 8 | 1.435 / 50 |  |
| 13 | infinity | -5.49793 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 1.326 | -2.013E-07 | -4.457E-10 | 3.147E-13 | -1.513E-16 | 3.487E-20 | -2.575E-24 |
| 2 | 0 | 2.863E-07 | -1.806E-10 | 1.593E-13 | 4.444E-17 | -6.001E-20 | 1.777E-23 |
| 9 | 0 | 9.194E-07 | 9.549E-10 | -2.721E-13 | 1.107E-16 | -4.843E-20 | 5.51E-24 |
| 10 | 0 | 1.532E-06 | 8.778E-10 | 3.84E-15 | -9.903E-17 | 6.608E-20 | -1.801E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length, position 1 | 1 | 96.87 | mm | 0.387 | printed | Table VIII in text.md |
| f_2 | focal length, position 2 | 2 | 95.96 | mm | 0.384 | printed | Table VIII in text.md |
| f_3 | focal length, position 3 | 3 | 98.07 | mm | 0.392 | printed | Table VIII in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic constant 1.326 is printed without a visible column. A ray trace shows that it belongs to
  surface 1.
- The last asphere term of surface 1 is printed as "-0.2575e-2.spsp.3", read as -0.2575e-23.
- The prints of this maker give the refractive index at the d line, but the printed focal length is
  the one for green light (e line, 546 nm), the main color of such a tube. With the index moved to
  the e line by the Abbe number (n + 0.24 (n - 1) / V) the calculated focal length is 96.83 mm. With
  the printed indices it is a little longer, that is the difference listed here.
- The table was read by an AI from the text of the patent and traced before it was taken.
