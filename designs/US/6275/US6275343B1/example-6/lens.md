# Telecentric projector lens with prism, 13.6 mm F/3, example 6

- lens: US6275343B1/example-6
- source: US6275343B1
- example: Example 6, Table 6, in text.md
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
| 1 | 59.162 | 4 | 1.48749/70.44 |  |
| 2 | 26.134 | 13.2 | air |  |
| 3 | 153.479 | 5 | 1.49270/57.49 |  |
| 4 | 18.419 | 45 | air | asphere |
| 5 | 35.872 | 3 | 1.85000/40.04 |  |
| 6 | 21.19 | 1.5 | air |  |
| 7 | infinity | 0.7 | air | stop |
| 8 | 29.378 | 3.5 | 1.75520/27.53 |  |
| 9 | -178.054 | 16.5 | air |  |
| 10 | 90.864 | 1.9 | 1.75520/27.53 |  |
| 11 | 31.425 | 6 | 1.61800/63.39 |  |
| 12 | -43.387 | 0.3 | air |  |
| 13 | -90.1 | 2 | 1.68150/36.64 |  |
| 14 | 29.709 | 2.1 | air |  |
| 15 | 33.056 | 7 | 1.49310/83.58 |  |
| 16 | -40.667 | 0.3 | air |  |
| 17 | 169.674 | 2.4 | 1.68150/36.64 |  |
| 18 | 30.391 | 4.1 | air |  |
| 19 | 111.899 | 5 | 1.49310/83.58 |  |
| 20 | -49.645 | 0.3 | air |  |
| 21 | 40.01 | 5 | 1.49310/83.58 |  |
| 22 | -189.313 | 10 | air |  |
| 23 | infinity | 30 | 1.51680/64.20 | prism |
| 24 | infinity | 0.7871721 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | -1 | -4.2119E-06 | -9.3369E-09 | 5.6418E-13 |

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
