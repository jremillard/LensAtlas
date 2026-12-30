# Zoom projection lens, 15 elements, focal length 1 to 1.563, f/2.5

- lens: US7672062B2/example-3
- source: US7672062B2
- example: Table 3 in text.md
- type: zoom projection lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.563
- f_number: 2.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Fujinon for a projector. The rows run from the screen side to the display.
It has 15 elements with spherical surfaces only. The focal length is 1 to 1.563 at f/2.5. The last
block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d12 | d16 | d18 | d33 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.5 | 0.1045 | 1.6029 | 0.1984 | 0.3908 | -2.7944e-05 |
| 2 | 1.368 | 2.5 | 0.9246 | 0.8877 | 0.1949 | 0.2895 | -4.8146e-05 |
| 3 | 1.563 | 2.5 | 1.2401 | 0.6102 | 0.1702 | 0.2762 | -4.22479e-05 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.7768 | 0.1282 | 1.80518 / 25.4 | element 1 |
| 2 | 3.3732 | 0.3811 | air |  |
| 3 | 11.0403 | 0.2439 | 1.48749 / 70.4 | element 2 |
| 4 | -41.5513 | 0.0086 | air |  |
| 5 | 3.1963 | 0.5398 | 1.7725 / 49.6 | element 3 |
| 6 | -63.2413 | d6 | air |  |
| 7 | 2.5034 | 0.0812 | 1.497 / 81.5 | element 4 |
| 8 | 1.346 | 0.4613 | air |  |
| 9 | -10.5895 | 0.0726 | 1.497 / 81.5 | element 5 |
| 10 | 1.2308 | 0.1115 | air |  |
| 11 | 1.2724 | 0.2318 | 1.7725 / 49.6 | element 6 |
| 12 | 2.021 | d12 | air |  |
| 13 | -1.7519 | 0.0484 | 1.713 / 53.9 | element 7 |
| 14 | 1.7519 | 0.37 | air |  |
| 15 | 4.2362 | 0.1963 | 1.80518 / 25.4 | element 8 |
| 16 | -4.2362 | d16 | air |  |
| 17 | 4.7461 | 0.1735 | 1.5168 / 64.2 | element 9 |
| 18 | -5.7329 | d18 | air |  |
| 19 | infinity | 1.1006 | air | stop |
| 20 | -9.9132 | 0.0826 | 1.83481 / 42.7 | element 10 |
| 21 | 2.7212 | 0.0704 | air |  |
| 22 | 3.3538 | 0.2667 | 1.497 / 81.5 | element 11 |
| 23 | -2.4165 | 0.0086 | air |  |
| 24 | 3.9504 | 0.3544 | 1.497 / 81.5 | element 12 |
| 25 | -1.5961 | 0.0935 | air |  |
| 26 | -1.5279 | 0.0684 | 1.64769 / 33.8 | element 13 |
| 27 | -19.487 | 0.0086 | air |  |
| 28 | 5.0905 | 0.2655 | 1.497 / 81.5 | element 14 |
| 29 | -3.0003 | 0.0086 | air |  |
| 30 | 3.1609 | 0.1989 | 1.48749 / 70.4 | element 15 |
| 31 | -36.6159 | 0.595 | air |  |
| 32 | infinity | 2.56 | 1.51633 / 64.1 | glass block or cover glass |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 3 in text.md |
| f_2 | focal length | position 2 | 1.368 | mm | 0.00547 | printed | Table 3 in text.md |
| f_3 | focal length | position 3 | 1.563 | mm | 0.00625 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- The text gives the F-number: it stays the same over the whole zoom range. The field is not given.
- The table was read by an AI from the text of the patent and traced before it was taken.
