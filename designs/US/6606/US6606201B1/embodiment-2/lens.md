# Zoom lens for a projector, 10 elements, 21 to 17.5 mm

- lens: US6606201B1/embodiment-2
- source: US6606201B1
- example: Embodiment 2 in text.md
- type: projection zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.5 to 21
- f_number: 2.25 to 2
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 10 elements
and 1 aspheric surface. The focal length is 17.5 to 21 mm at f/2.25 to 2. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent uses epsilon = 1 + K for the conic constant.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d8 | d12 | d22 |
|---|---|---|---|---|---|---|
| 1 | 21 | 2.25 | 6.939 | 2.669 | 11.07 | 7.000686 |
| 2 | 19 | not given | 9.267 | 5.005 | 6.405 | 7.00076 |
| 3 | 17.5 | 2 | 11.411 | 6.464 | 2.803 | 7.000468 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.996 | 2.5 | 1.618 / 63.39 | element 1 |
| 2 | 18 | 7.639 | air |  |
| 3 | 31.04 | 2.5 | 1.5251 / 56.38 | element 2 |
| 4 | 16.454 | d4 | air | asphere |
| 5 | -182.344 | 3.65 | 1.75 / 25.14 | element 3 |
| 6 | -48.931 | 8.174 | air |  |
| 7 | 29.57 | 2.954 | 1.75 / 25.14 | element 4 |
| 8 | 62.412 | d8 | air |  |
| 9 | infinity | 4.5 | air |  |
| 10 | 335.161 | 2.5 | 1.75 / 25.14 | element 5 |
| 11 | 29.305 | 5.045 | 1.6935 / 50.29 | element 6 |
| 12 | -50.749 | d12 | air |  |
| 13 | -31.93 | 2.5 | 1.75 / 25.14 | element 7 |
| 14 | 50.847 | 3.344 | air |  |
| 15 | -162.133 | 5.384 | 1.618 / 63.39 | element 8 |
| 16 | -30.112 | 0.3 | air |  |
| 17 | 608.239 | 4.998 | 1.618 / 63.39 | element 9 |
| 18 | -56.155 | 0.3 | air |  |
| 19 | 44.903 | 6.034 | 1.7545 / 51.57 | element 10 |
| 20 | -184.68 | 2 | air |  |
| 21 | infinity | 28 | 1.5168 / 64.2 | prism of the projector |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -1.060506 | 5.3927E-06 | -5.3237E-08 | 4.6953E-11 | -4.4854E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21 | mm | 0.084 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 19 | mm | 0.076 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 17.5 | mm | 0.07 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is calculated from the screen to the display panel. The patent prints the F-number for
  the two ends only.
- The table was read by an AI from the text of the patent and traced before it was taken.
