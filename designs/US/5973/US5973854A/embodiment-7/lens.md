# Zoom lens, 15 elements, 22.5 to 312 mm, f/4.1 to 5.8

- lens: US5973854A/embodiment-7
- source: US5973854A
- example: Embodiment 7 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.5 to 312
- f_number: 4.1 to 5.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 15 elements and 5
aspheric surfaces. The focal length is 22.5 to 312 mm at f/4.1 to 5.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d13 | d20 | d28 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 22.5 | 4.1 | 0.899 | 26.777 | 4.398 | 5 | 31.32776 |
| 2 | 85 | 5.5 | 33.111 | 13.862 | 1.437 | 17.636 | 52.33823 |
| 3 | 312 | 5.8 | 59.391 | 0.7 | 0.198 | 15.551 | 62.35997 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.707 | 1.6 | 1.834 / 37.05 | element 1 |
| 2 | 53.5 | 7.8 | 1.4931 / 83.58 | element 2 |
| 3 | -1206.52 | 0.1 | air |  |
| 4 | 52.54 | 6.5 | 1.4931 / 83.58 | element 3 |
| 5 | 387.306 | d5 | air |  |
| 6 | 73.079 | 1 | 1.8042 / 46.5 | element 4, asphere |
| 7 | 15.683 | 6.93 | air |  |
| 8 | -40.462 | 1 | 1.7545 / 51.57 | element 5 |
| 9 | 69.678 | 0.1 | air |  |
| 10 | 28.716 | 3.44 | 1.75 / 25.14 | element 6 |
| 11 | -35.706 | 1.1 | air |  |
| 12 | -24.416 | 1 | 1.7545 / 51.57 | element 7 |
| 13 | 94.533 | d13 | air |  |
| 14 | infinity | 0.1 | air | stop |
| 15 | 19.493 | 4.1 | 1.48749 / 70.44 | element 8, asphere |
| 16 | -74.56 | 0.1 | air |  |
| 17 | 19.077 | 3.527 | 1.48749 / 70.44 | element 9 |
| 18 | 2044.363 | 1.546 | air |  |
| 19 | -36.938 | 1 | 1.80741 / 31.59 | element 10 |
| 20 | 33.157 | d20 | air |  |
| 21 | 21.455 | 3.93 | 1.5168 / 64.2 | element 11 |
| 22 | -46.318 | 0.1 | air |  |
| 23 | 179.187 | 2.04 | 1.75 / 25.14 | element 12 |
| 24 | -38.788 | 1.5 | air |  |
| 25 | -51.159 | 1 | 1.834 / 37.05 | element 13, asphere |
| 26 | 26.15 | 0.1 | air | asphere |
| 27 | 14.706 | 1 | 1.48749 / 70.44 | element 14 |
| 28 | 15.197 | d28 | air |  |
| 29 | 20.904 | 1.645 | 1.713 / 53.93 | element 15, asphere |
| 30 | 23.686 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | 2.2917E-06 | -2.2836E-08 | 7.551E-10 | -9.6274E-12 | 6.7169E-14 | -2.4702E-16 | 3.7318E-19 |
| 15 | 0 | -2.4149E-06 | -1.7275E-08 | 1.5289E-10 | 1.4656E-12 | -1.4069E-14 | 0 | 0 |
| 25 | 0 | -7.2345E-06 | -6.4833E-09 | -8.7712E-09 | -8.1898E-12 | 7.9533E-13 | 2.1851E-14 | -2.7542E-16 |
| 26 | 0 | 7.0463E-05 | 3.0519E-07 | -1.0149E-08 | -4.1997E-11 | 2.0979E-12 | 1.631E-14 | -3.3318E-16 |
| 29 | 0 | -4.8841E-07 | -3.716E-09 | -1.05E-10 | 3.5226E-13 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.5 | mm | 0.09 | printed | Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 85 | mm | 0.34 | printed | Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 312 | mm | 1.25 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A4 of surface 15 is printed as -0.24149 x 01^-5 and was read as x 10^-5.
- The table was read by an AI from the text of the patent and traced before it was taken.
