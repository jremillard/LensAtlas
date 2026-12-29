# Telecentric projector lens with prism, 16.7 mm F/3, example 3

- lens: US6275343B1/example-3
- source: US6275343B1
- example: Example 3, Table 3, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.7
- f_number: 3.0
- wavelength_um: 0.5876
- reading: AI

## Description

A wide lens for a rear projector with liquid crystal or mirror chips, by Minolta. It is telecentric
on the side of the chips, and leaves room there for the prism that joins the red, green and blue
pictures.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 199.53 | 3.1 | 1.51680/64.20 |  |
| 2 | 26.454 | 8.3 | air |  |
| 3 | 36.771 | 4.4 | 1.49300/58.34 |  |
| 4 | 19.034 | 47 | air | asphere |
| 5 | 63.951 | 3 | 1.80358/25.38 | asphere |
| 6 | -161.322 | 0.2 | air |  |
| 7 | infinity | 16.3 | air | stop |
| 8 | -802.787 | 2.2 | 1.68150/36.64 |  |
| 9 | 36.592 | 2.4 | air |  |
| 10 | 41.287 | 6.3 | 1.49310/83.58 |  |
| 11 | -35.859 | 0.3 | air |  |
| 12 | -261.502 | 2.4 | 1.68150/36.64 |  |
| 13 | 38.369 | 2.4 | air |  |
| 14 | 41.327 | 7.2 | 1.49310/83.58 |  |
| 15 | -41.327 | 0.3 | air |  |
| 16 | 242.124 | 2.8 | 1.68150/36.64 |  |
| 17 | 32.204 | 4.9 | air |  |
| 18 | 84.571 | 5.5 | 1.49310/83.58 |  |
| 19 | -75.196 | 0.3 | air |  |
| 20 | 40.282 | 7 | 1.49310/83.58 |  |
| 21 | -156.717 | 11.3 | air |  |
| 22 | infinity | 32 | 1.51680/64.20 | prism |
| 23 | infinity | 0.8295965 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | -1 | -4.4192E-06 | -1.2036E-08 | -9.9053E-13 |
| 5 | 0 | -5.291E-06 | 5.324E-09 | -4.9495E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.7 | mm | 0.0668 | printed | table header |
| f_12 | focal length of the first two groups, surfaces 1 to 6 |  | 68.876 | mm | 0.28 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent draws and calculates the lens with the screen at infinity, the light coming from the
  screen side.
- The letter epsilon of the patent is 1 + K; K here is epsilon - 1.
- The last two surfaces are the prism. The distance from the prism to the chip is calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
