# Zoom lens, 5 elements, 5.486 to 9.223 mm

- lens: US7046453B1/embodiment-1
- source: US7046453B1
- example: Embodiment 1, tables 1 and 2 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 5.486 to 9.223
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nucam Corporation from the patent "Stepwise variable zoom lens system". It has 5
elements and 4 aspheric surfaces. The focal length is 5.486 to 9.223 mm. The table gives 2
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

| position | focal length | d2 | d7 | d11 |
|---|---|---|---|---|
| 1 | 5.486 | 5.133 | 0.431 | 0.5 |
| 2 | 9.223 | 2.201 | 3.363 | 0.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.17 | 0.6 | 1.53 / 55.9 | element 1, asphere |
| 2 | 4.184 | d2 | air | asphere |
| 3 | 2.7 | 2.6 | 1.714 / 53.9 | stop |
| 4 | -4.896 | 0.4 | 1.806 / 25.5 | element 3 |
| 5 | -16.37 | 0.4 | air |  |
| 6 | -5.145 | 0.6 | 1.586 / 30.1 | element 4, asphere |
| 7 | 4.029 | d7 | air | asphere |
| 8 | 39.38 | 1.672 | 1.517 / 64.2 | element 5 |
| 9 | -5.329 | 2.23 | air |  |
| 10 | infinity | 0.3 | 1.517 / 64.2 | plate |
| 11 | infinity | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 10 | -6.50884E-03 | 9.5877E-04 | -6.57142E-05 | -9.37298E-08 | 1.84416E-07 |
| 2 | -15.604 | 1.89365E-02 | -6.59529E-03 | 1.85936E-03 | -2.76315E-04 | 1.6612E-05 |
| 6 | 10 | -4.10924E-02 | -8.70482E-04 | 1.06907E-02 | -1.01026E-02 | 2.90921E-03 |
| 7 | -10 | -2.67435E-03 | -4.28714E-04 | 3.97223E-03 | -1.91713E-03 | 3.13116E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf_1 | paraxial focus from the last surface | position 1 | 0.5 | mm | 0.1 | printed | Embodiment 1, tables 1 and 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.5 | mm | 0.1 | printed | Embodiment 1, tables 1 and 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal lengths of the whole lens, only their ratio z=1.680; the table gives
  1.681.
- The table was read by an AI from the text of the patent and traced before it was taken.
