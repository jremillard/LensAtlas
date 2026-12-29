# Telecentric projector lens with prism, 14 mm F/3, example 5

- lens: US6275343B1/example-5
- source: US6275343B1
- example: Example 5, Table 5, in text.md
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
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.288 | 3.5 | 1.48749/70.44 |  |
| 2 | 22.848 | 8 | air |  |
| 3 | 35.813 | 4.5 | 1.49300/58.34 |  |
| 4 | 15.722 | 37 | air | asphere |
| 5 | 22.037 | 2.5 | 1.83400/37.34 |  |
| 6 | 15.205 | 2.2 | air |  |
| 7 | infinity | 0 | air | stop |
| 8 | 20.985 | 2.5 | 1.80358/25.38 | asphere |
| 9 | 630.14 | 11.5 | air |  |
| 10 | -43.196 | 2.2 | 1.75520/27.53 |  |
| 11 | 19.887 | 9 | 1.61800/63.39 |  |
| 12 | -26.241 | 0.3 | air |  |
| 13 | 145.159 | 2 | 1.68150/36.64 |  |
| 14 | 30.38 | 4.3 | air |  |
| 15 | 106.267 | 6.4 | 1.49310/83.58 |  |
| 16 | -40.27 | 0.3 | air |  |
| 17 | 32.827 | 9.5 | 1.49310/83.58 |  |
| 18 | -72.527 | 9 | air |  |
| 19 | infinity | 27 | 1.51680/64.20 | prism |
| 20 | infinity | 0.923143 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | -1 | 2.7414E-06 | -1.4397E-08 | -3.4547E-11 |
| 8 | 0 | 1.6008E-06 | 7.8596E-08 | -7.2404E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14 | mm | 0.056 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent draws and calculates the lens with the screen at infinity, the light coming from the
  screen side.
- The letter epsilon of the patent is 1 + K; K here is epsilon - 1.
- The last two surfaces are the prism. The distance from the prism to the chip is calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
