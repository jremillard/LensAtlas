# Telecentric projector lens with prism, 17 mm F/3, example 10

- lens: US6275343B1/example-10
- source: US6275343B1
- example: Example 10, Table 10, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.0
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
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.995 | 4.4 | 1.48749/70.44 |  |
| 2 | 26.161 | 12 | air |  |
| 3 | 74.584 | 5.6 | 1.49270/57.49 |  |
| 4 | 18.899 | 48.4 | air | asphere |
| 5 | 22.837 | 2 | 1.80518/25.43 |  |
| 6 | 20.03 | 3.5 | air |  |
| 7 | 61.131 | 3.9 | 1.75690/29.69 |  |
| 8 | -113.879 | 1.9 | air |  |
| 9 | infinity | 21.1 | air | stop |
| 10 | -269.249 | 4 | 1.49700/81.61 |  |
| 11 | -37.244 | 0.3 | air |  |
| 12 | -107.207 | 2.4 | 1.68150/36.64 |  |
| 13 | 36.912 | 2 | air |  |
| 14 | 34.173 | 7.8 | 1.49700/81.61 |  |
| 15 | -47.562 | 0.3 | air |  |
| 16 | -265.161 | 2.8 | 1.68150/36.64 |  |
| 17 | 31.457 | 3.8 | air |  |
| 18 | 52.182 | 7 | 1.49310/83.58 |  |
| 19 | -51.292 | 0.3 | air |  |
| 20 | 35.751 | 7 | 1.49310/83.58 |  |
| 21 | -7249.529 | 6 | air |  |
| 22 | infinity | 32.5 | 1.51680/64.20 | prism |
| 23 | infinity | 6.82098 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | -1 | 1.5993E-06 | -7.5948E-09 | -7.4659E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17 | mm | 0.068 | printed | table header |
| f_12 | focal length of the first two groups, surfaces 1 to 8 |  | 101.011 | mm | 0.4 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent draws and calculates the lens with the screen at infinity, the light coming from the
  screen side.
- The letter epsilon of the patent is 1 + K; K here is epsilon - 1.
- The last two surfaces are the prism. The distance from the prism to the chip is calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
