# Zoom lens, 12 elements, 39.4 to 101.3 mm, f/4.66 to 6.4

- lens: US4854682A/embodiment-2
- source: US4854682A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.4 to 101.3
- f_number: 4.66 to 6.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact high vari-focal ratio zoom lens
system". It has 12 elements and 1 aspheric surface. The focal length is 39.4 to 101.3 mm at f/4.66
to 6.4. The table gives 3 positions.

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

| position | focal length | F-number | d6 | d21 | d25 |
|---|---|---|---|---|---|
| 1 | 39.4 | 4.66 | 2.666 | 17.925 | 10.00058 |
| 2 | 63 | not given | 10.936 | 9.655 | 28.38488 |
| 3 | 101.3 | 6.4 | 17.317 | 3.274 | 56.59775 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 253.2521 | 1.3 | 1.834 / 37.16 | element 1 |
| 2 | 30.0031 | 1.1496 | air |  |
| 3 | 39.9451 | 3.7019 | 1.618 / 63.38 | element 2 |
| 4 | 158.5374 | 0.5624 | air |  |
| 5 | 28.688 | 5.0515 | 1.54771 / 62.83 | element 3 |
| 6 | -87.2809 | d6 | air |  |
| 7 | -31.688 | 1.473 | 1.7725 / 49.66 | element 4 |
| 8 | 25.9508 | 0.7685 | air |  |
| 9 | 33.7653 | 2.4276 | 1.80518 / 25.43 | element 5, asphere |
| 10 | -162.8684 | 1.9938 | air |  |
| 11 | 590.5099 | 1.9326 | 1.49216 / 57.5 | element 6 |
| 12 | 626.99 | 4.7004 | air |  |
| 13 | infinity | 3.5763 | air | stop |
| 14 | -261.7556 | 2.8464 | 1.64769 / 33.8 | element 7 |
| 15 | -32.86 | 0.4572 | air |  |
| 16 | 36.3861 | 4.4576 | 1.61484 / 51.17 | element 8 |
| 17 | -35.1234 | 1.1261 | air |  |
| 18 | -22.1084 | 1.5527 | 1.74 / 28.29 | element 9 |
| 19 | 29.9068 | 0.864 | air |  |
| 20 | 39.972 | 4.346 | 1.603 / 65.48 | element 10 |
| 21 | -20.6703 | d21 | air |  |
| 22 | -29.7725 | 3.8438 | 1.7847 / 26.22 | element 11 |
| 23 | -17.8475 | 1.7044 | air |  |
| 24 | -17.0271 | 2 | 1.7725 / 49.66 | element 12 |
| 25 | 137.0348 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 5.0346E-08 | 7.7315E-09 | -2.028E-11 | -3.709E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.4 | mm | 0.158 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 63 | mm | 0.252 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 101.3 | mm | 0.405 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
