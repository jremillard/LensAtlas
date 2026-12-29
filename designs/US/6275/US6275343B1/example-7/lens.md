# Telecentric projector lens with prism, 13.6 mm F/3, example 7

- lens: US6275343B1/example-7
- source: US6275343B1
- example: Example 7, Table 7, in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.6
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
| 1 | 59.146 | 4 | 1.48749/70.44 |  |
| 2 | 26.131 | 13.2 | air |  |
| 3 | 234.521 | 5 | 1.49270/57.49 |  |
| 4 | 18.311 | 45 | air | asphere |
| 5 | 28.986 | 3 | 1.85000/40.04 |  |
| 6 | 20.434 | 1.2 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 34.655 | 3.5 | 1.75520/27.53 |  |
| 9 | -179.597 | 15 | air |  |
| 10 | 55.466 | 1.9 | 1.68150/36.64 |  |
| 11 | 31.369 | 2 | air |  |
| 12 | 34.655 | 6 | 1.49310/83.58 |  |
| 13 | -34.368 | 0.3 | air |  |
| 14 | -92.901 | 2 | 1.68150/36.64 |  |
| 15 | 30.965 | 2.1 | air |  |
| 16 | 31.751 | 7 | 1.49310/83.58 |  |
| 17 | -39.828 | 0.3 | air |  |
| 18 | 756.842 | 2.4 | 1.68150/36.64 |  |
| 19 | 27.062 | 4.1 | air |  |
| 20 | 76.47 | 5 | 1.49310/83.58 |  |
| 21 | -49.975 | 0.3 | air |  |
| 22 | 37.566 | 5 | 1.49310/83.58 |  |
| 23 | -235.184 | 8 | air |  |
| 24 | infinity | 33 | 1.51680/64.20 | prism |
| 25 | infinity | 1.156688 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | -1 | -5.5889E-06 | -9.7883E-09 | 3.6472E-12 |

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
