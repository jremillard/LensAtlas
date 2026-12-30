# Zoom lens, 6 elements, 4.898 to 8.728 mm

- lens: US7046453B1/embodiment-5
- source: US7046453B1
- example: Embodiment 5, tables 9 and 10 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 4.898 to 8.728
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nucam Corporation from the patent "Stepwise variable zoom lens system". It has 6
elements and 4 aspheric surfaces. The focal length is 4.898 to 8.728 mm. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | d2 | d10 | d14 |
|---|---|---|---|---|
| 1 | 4.898 | 5.24 | 1.927 | 0.5 |
| 2 | 8.728 | 2.568 | 4.599 | 0.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.114 | 0.6 | 1.543 / 56 | element 1, asphere |
| 2 | 3.708 | d2 | air | asphere |
| 3 | 2.925 | 1.117 | 1.804 / 46.5 | stop |
| 4 | -11.208 | 0.558 | air |  |
| 5 | -4.977 | 0.572 | 1.805 / 25.5 | element 3 |
| 6 | 4.84 | 0.145 | air |  |
| 7 | 2.85 | 1.115 | 1.517 / 64.2 | element 4 |
| 8 | 10.275 | 0.2 | air |  |
| 9 | 3.938 | 0.798 | 1.52 / 51.4 | element 5, asphere |
| 10 | 2.864 | d10 | air | asphere |
| 11 | -26.937 | 1.33 | 1.713 / 53.8 | element 6 |
| 12 | -7.622 | 0.597 | air |  |
| 13 | infinity | 0.3 | 1.517 / 64.2 | plate |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1.541916 | -2.17713E-04 | -1.46712E-04 | 6.92152E-06 | 4.36252E-07 |
| 2 | 0.062104 | 1.17334E-03 | -1.75252E-04 | -6.45287E-05 | 1.36159E-05 |
| 9 | -5.002061 | -3.43674E-02 | -8.12569E-03 | -1.39806E-03 | -1.5173E-04 |
| 10 | -4.167022 | -3.50275E-03 | -5.8933E-03 | -1.21543E-04 | 4.07579E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf_1 | paraxial focus from the last surface | position 1 | 0.5 | mm | 0.1 | printed | Embodiment 5, tables 9 and 10 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.5 | mm | 0.1 | printed | Embodiment 5, tables 9 and 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal lengths of the whole lens, only their ratio z=1.791; the table gives
  1.782.
- The table was read by an AI from the text of the patent and traced before it was taken.
