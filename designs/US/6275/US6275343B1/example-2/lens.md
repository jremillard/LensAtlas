# Telecentric projector lens with prism, 16.7 mm F/3, example 2

- lens: US6275343B1/example-2
- source: US6275343B1
- example: Example 2, Table 2, in text.md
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
| 1 | 192.628 | 3.1 | 1.51680/64.20 |  |
| 2 | 25.931 | 8.3 | air |  |
| 3 | 39.152 | 4.4 | 1.49300/58.34 |  |
| 4 | 19.182 | 47 | air | asphere |
| 5 | 53.352 | 3 | 1.80358/25.38 | asphere |
| 6 | -210.082 | 0.3 | air |  |
| 7 | infinity | 15.7 | air | stop |
| 8 | -294.114 | 2.2 | 1.80518/25.43 |  |
| 9 | 54.136 | 4.5 | 1.61800/63.39 |  |
| 10 | -66.161 | 2.5 | air |  |
| 11 | -182.469 | 2.4 | 1.68150/36.64 |  |
| 12 | 33.904 | 2.4 | air |  |
| 13 | 37.908 | 8 | 1.49310/83.58 |  |
| 14 | -37.908 | 0.3 | air |  |
| 15 | 128.145 | 2.8 | 1.68150/36.64 |  |
| 16 | 32.653 | 4.9 | air |  |
| 17 | 137.824 | 5.6 | 1.49310/83.58 |  |
| 18 | -57.246 | 0.3 | air |  |
| 19 | 43.413 | 7.4 | 1.49310/83.58 |  |
| 20 | -95.205 | 10 | air |  |
| 21 | infinity | 34 | 1.51680/64.20 | prism |
| 22 | infinity | 0.4138803 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | -1 | -4.913E-06 | -1.3094E-08 | 1.2628E-13 |
| 5 | 0 | -4.0869E-06 | 6.6663E-09 | -5.3678E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.7 | mm | 0.0668 | printed | table header |
| f_12 | focal length of the first two groups, surfaces 1 to 6 |  | 55.696 | mm | 0.22 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent draws and calculates the lens with the screen at infinity, the light coming from the
  screen side.
- The letter epsilon of the patent is 1 + K; K here is epsilon - 1.
- The last two surfaces are the prism. The distance from the prism to the chip is calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
