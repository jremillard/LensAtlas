# Telecentric projector lens with prism, 14 mm F/3, example 4

- lens: US6275343B1/example-4
- source: US6275343B1
- example: Example 4, Table 4, in text.md
- type: projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.0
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
| 1 | 56.949 | 3.5 | 1.48749/70.44 |  |
| 2 | 24.421 | 12.2 | air |  |
| 3 | 86.868 | 4.5 | 1.49270/57.49 |  |
| 4 | 20.404 | 36 | air | asphere |
| 5 | 21.557 | 3 | 1.80741/31.59 |  |
| 6 | 15.241 | 2.2 | air |  |
| 7 | 19.987 | 3.5 | 1.75000/25.14 |  |
| 8 | infinity | 0.5 | air |  |
| 9 | infinity | 10.5 | air | stop |
| 10 | -29.898 | 2.2 | 1.75520/27.51 |  |
| 11 | 22.237 | 9 | 1.61800/63.39 |  |
| 12 | -23.265 | 0.3 | air |  |
| 13 | 117.095 | 2.5 | 1.68150/36.64 |  |
| 14 | 28.323 | 4.3 | air |  |
| 15 | 102.045 | 6 | 1.49700/81.61 |  |
| 16 | -38.473 | 0.3 | air |  |
| 17 | 32.282 | 8.7 | 1.49700/81.61 |  |
| 18 | -71.281 | 9 | air |  |
| 19 | infinity | 27 | 1.51680/64.20 | prism |
| 20 | infinity | 0.6461171 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | -1 | -6.494E-06 | -1.4838E-08 | 6.5447E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14 | mm | 0.056 | printed | table header |
| f_12 | focal length of the first two groups, surfaces 1 to 7 |  | 40.452 | mm | 0.16 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent draws and calculates the lens with the screen at infinity, the light coming from the
  screen side.
- The letter epsilon of the patent is 1 + K; K here is epsilon - 1.
- The last two surfaces are the prism. The distance from the prism to the chip is calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
