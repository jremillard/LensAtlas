# Zoom lens, 13 elements, 5.1 to 14.5 mm, f/3.6 to 4.6

- lens: US5963377A/example-9
- source: US5963377A
- example: Example 9 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 14.5
- f_number: 3.6 to 4.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking optical system for video shooting". It has
13 elements and 2 aspheric surfaces. The focal length is 5.1 to 14.5 mm at f/3.6 to 4.6. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d12 | d16 | d22 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 5.1 | 3.6 | 13.505 | 0.143 | 0.809 | 0.5 | 0.4987428 |
| 2 | 8.8 | 3.96 | 4.28 | 0.665 | 0.706 | 1.886 | 0.4987162 |
| 3 | 14.5 | 4.6 | 0.1 | 1.43 | 0.1 | 3.716 | 0.4986963 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.037 | 0.15 | 1.7725 / 49.77 | element 1 |
| 2 | 5.811 | 1.774 | air | asphere |
| 3 | 7.548 | 0.15 | 1.7725 / 49.77 | element 2 |
| 4 | 6.187 | 0.1 | air |  |
| 5 | 6.246 | 0.862 | 1.84666 / 23.83 | element 3 |
| 6 | 9.239 | d6 | air |  |
| 7 | 7.048 | 0.15 | 1.834 / 37.05 | element 4 |
| 8 | 3.275 | 1.276 | 1.6968 / 56.47 | element 5 |
| 9 | -8.844 | 0.15 | 1.75 / 25.14 | element 6 |
| 10 | -31.87 | 0.1 | air |  |
| 11 | 3.561 | 1.854 | 1.618 / 63.39 | element 7 |
| 12 | 3.522 | d12 | air |  |
| 13 | infinity | 0.202 | air | stop |
| 14 | -7.505 | 0.315 | 1.80518 / 25.43 | element 8 |
| 15 | -2.963 | 0.15 | 1.7495 / 50 | element 9 |
| 16 | 6.113 | d16 | air |  |
| 17 | 6.466 | 0.703 | 1.671 / 51.73 | element 10 |
| 18 | -4.099 | 0.1 | air |  |
| 19 | 6.63 | 0.478 | 1.67 / 57.07 | element 11 |
| 20 | -321.288 | 0.379 | air |  |
| 21 | -3.609 | 0.15 | 1.7552 / 27.51 | element 12 |
| 22 | 23.645 | d22 | air |  |
| 23 | infinity | 4 | 1.5168 / 64.2 | plate |
| 24 | infinity | 0.5 | air |  |
| 25 | infinity | 2 | 1.5168 / 64.2 | element 13 |
| 26 | -4 | d26 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -1.1744E-04 | -1.1084E-05 | 1.3491E-07 | -1.2471E-09 | -3.6737E-10 |
| 26 | 0 | 1.3532E-02 | -1.1449E-03 | 4.9295E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.036 | printed | Example 9 in text.md |
| f_2 | focal length | position 2 | 8.8 | mm | 0.0352 | printed | Example 9 in text.md |
| f_3 | focal length | position 3 | 14.5 | mm | 0.058 | printed | Example 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: d15 is printed as 0.450 and taken as 0.150. The printed total lengths (30.500,
  23.081 and 20.890) and the three focal lengths then follow; with 0.450 the lens is 0.3 too long
  and all focal lengths are up to 1 % too long.
- The table was read by an AI from the text of the patent and traced before it was taken.
