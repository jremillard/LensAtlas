# Telecentric projector lens with prism, 14 mm F/3, example 1

- lens: US6275343B1/example-1
- source: US6275343B1
- example: Example 1, Table 1, in text.md
- type: projection lens
- elements: 9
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
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 179.586 | 3.5 | 1.48749/70.44 |  |
| 2 | 22.101 | 8 | air |  |
| 3 | 31.041 | 4.5 | 1.49140/57.82 |  |
| 4 | 17.683 | 41.7 | air | asphere |
| 5 | 25.501 | 2.5 | 1.80518/25.46 | asphere |
| 6 | 75.273 | 0.5 | air |  |
| 7 | infinity | 15 | air | stop |
| 8 | -114.056 | 2.2 | 1.75520/27.53 |  |
| 9 | 19.23 | 8 | 1.61800/63.39 |  |
| 10 | -34.146 | 0.3 | air |  |
| 11 | 76.958 | 2 | 1.65412/39.62 |  |
| 12 | 26.263 | 4.3 | air |  |
| 13 | 189.654 | 5.7 | 1.49700/81.61 |  |
| 14 | -42.453 | 0.3 | air |  |
| 15 | 28.027 | 9 | 1.49700/81.61 |  |
| 16 | -119.185 | 5 | air |  |
| 17 | infinity | 27 | 1.51680/64.20 | prism |
| 18 | infinity | 1.395187 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | -1 | -8.6804E-06 | -3.2983E-08 | 1.2539E-11 |
| 5 | 0 | -9.0326E-06 | 4.2587E-08 | -7.534E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14 | mm | 0.056 | printed | table header |
| f_12 | focal length of the first two groups, surfaces 1 to 6 |  | 48.929 | mm | 0.2 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent draws and calculates the lens with the screen at infinity, the light coming from the
  screen side.
- The letter epsilon of the patent is 1 + K; K here is epsilon - 1.
- The last two surfaces are the prism. The distance from the prism to the chip is calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
