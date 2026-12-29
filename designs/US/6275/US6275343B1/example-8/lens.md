# Telecentric projector lens with prism, 13.6 mm F/2.7, example 8

- lens: US6275343B1/example-8
- source: US6275343B1
- example: Example 8, Table 8, in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.6
- f_number: 2.7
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
| 1 | 60.143 | 4 | 1.48749/70.44 |  |
| 2 | 26.338 | 13.2 | air |  |
| 3 | 71.695 | 5 | 1.49270/57.49 |  |
| 4 | 14.814 | 45 | air | asphere |
| 5 | 36.83 | 3 | 1.85000/40.04 |  |
| 6 | 22.912 | 1.5 | air |  |
| 7 | infinity | 0.7 | air | stop |
| 8 | 30.072 | 3.5 | 1.75520/27.53 |  |
| 9 | -112.407 | 10 | air |  |
| 10 | 51.037 | 1.9 | 1.74000/31.72 |  |
| 11 | 31.558 | 2 | air |  |
| 12 | 34.655 | 6.5 | 1.49310/83.58 |  |
| 13 | -33.461 | 1.3 | air |  |
| 14 | -32.595 | 2 | 1.74000/31.72 |  |
| 15 | 36.697 | 2.1 | air |  |
| 16 | 40.227 | 7.5 | 1.49310/83.58 |  |
| 17 | -30.745 | 0.3 | air |  |
| 18 | 102.973 | 2.4 | 1.68150/36.64 |  |
| 19 | 30.277 | 4.1 | air |  |
| 20 | 155.89 | 5.5 | 1.49310/83.58 |  |
| 21 | -45.887 | 0.3 | air |  |
| 22 | 38.02 | 6.5 | 1.49310/83.58 |  |
| 23 | -147.657 | 8 | air |  |
| 24 | infinity | 33 | 1.51680/64.20 | prism |
| 25 | infinity | 0.7316591 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | -1 | 4.7499E-06 | -6.6618E-09 | -1.767E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.6 | mm | 0.0544 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent draws and calculates the lens with the screen at infinity, the light coming from the
  screen side.
- The letter epsilon of the patent is 1 + K; K here is epsilon - 1.
- The last two surfaces are the prism. The distance from the prism to the chip is calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
