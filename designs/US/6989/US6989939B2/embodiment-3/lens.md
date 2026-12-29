# Zoom projector lens 15.3 to 18.1 mm F/2, embodiment 3

- lens: US6989939B2/embodiment-3
- source: US6989939B2
- example: Numerical embodiment 3, in text.md
- type: zoom projection lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.3 to 18.1
- f_number: 2.0
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a projector with liquid crystal displays, by Canon. The first group is negative and
stays in place, so there is much room behind the lens for the prisms that join the three colors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | d10 | d17 | d20 | d24 | d28 | focal length | F-number |
|---|---|---|---|---|---|---|---|
| 1 | 12.24 | 1 | 1 | 1.54 | 2.02 | 15.3 | 2 |
| 2 | 4.58 | 2.79 | 7.56 | 1.3 | 1.54 | 17.1 | not given |
| 3 | 0.99 | 3.77 | 11.2 | 0.66 | 1.07 | 18.1 | 2.3 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115.356 | 3.593 | 1.72000/50.2 |  |
| 2 | -1411.068 | 0.065 | air |  |
| 3 | 50.378 | 1.582 | 1.69680/55.5 |  |
| 4 | 23.001 | 6.117 | air |  |
| 5 | 1208.83 | 1.79 | 1.69680/55.5 |  |
| 6 | 35.77 | 6.198 | air |  |
| 7 | -36.326 | 1.626 | 1.69680/55.5 | asphere |
| 8 | 92.829 | 7.506 | air |  |
| 9 | -106.651 | 4.537 | 1.83400/37.2 |  |
| 10 | -35.136 | d10 | air |  |
| 11 | 43.718 | 5.028 | 1.63980/34.5 |  |
| 12 | -895.592 | 22.986 | air |  |
| 13 | 23.758 | 1.702 | 1.65160/58.6 |  |
| 14 | 15.326 | 19.386 | air |  |
| 15 | infinity | 4.52962 | air | stop stop |
| 16 | 73.46 | 4.509 | 1.51633/64.1 |  |
| 17 | -26.599 | d17 | air |  |
| 18 | -51.513 | 1.616 | 1.83400/37.2 |  |
| 19 | 29.012 | 5.719 | 1.51823/58.9 |  |
| 20 | -29.072 | d20 | air |  |
| 21 | -29.187 | 1.605 | 1.83400/37.2 |  |
| 22 | 51.207 | 0.15 | air |  |
| 23 | 42.108 | 5.421 | 1.80518/25.4 |  |
| 24 | -42.704 | d24 | air |  |
| 25 | -68.804 | 1.605 | 1.80518/25.4 |  |
| 26 | 24.157 | 11.464 | 1.60311/60.6 |  |
| 27 | -24.499 | 1.702 | 1.80518/25.4 |  |
| 28 | -41.387 | d28 | air |  |
| 29 | 73.388 | 5.224 | 1.84666/23.8 |  |
| 30 | -72.276 | 1 | air |  |
| 31 | infinity | 60 | 1.74400/44.8 | prism block |
| 32 | infinity | 6 | 1.51633/64.1 | prism block |
| 33 | infinity | 10.14085 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.0289758 | -1.24937E-07 | 3.2469E-09 | -2.37336E-11 | 5.25583E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.3 | mm | 0.12 | printed | zoom table |
| f_2 | focal length | position 2 | 17.1 | mm | 0.12 | printed | zoom table |
| f_3 | focal length | position 3 | 18.1 | mm | 0.12 | printed | zoom table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The F-number is printed only for the two ends of the zoom range.
- The focal lengths are printed with one digit after the point; they agree within 0.7 %. The image
  stays at one place within 0.03 mm.
- Surface 7 is aspheric. The patent does not explain the letters; K is the conic constant and A, B,
  C, D are the terms of h^4, h^6, h^8, h^10.
- The last thickness, from the prism block to the display, is not printed; it is calculated for a
  far screen.
- Field: the text gives none for this example.
- The table was read by an AI from the text of the patent and traced before it was taken.
