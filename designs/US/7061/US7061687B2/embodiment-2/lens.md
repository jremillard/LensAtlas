# Zoom lens, 6 elements, 2.3 to 6.44 mm

- lens: US7061687B2/embodiment-2
- source: US7061687B2
- example: Embodiment 2, tables 4 to 6 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.3 to 6.44
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens, and electronic apparatus using the
same". It has 6 elements and 7 aspheric surfaces. The focal length is 2.3 to 6.44 mm. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | d4 | d8 | d12 | d14 |
|---|---|---|---|---|---|
| 1 | 2.3 | 3.64 | 0.526 | 0.75 | 0.35 |
| 2 | 4.5 | 1.444 | 0.34 | 3.134 | 0.35 |
| 3 | 6.44 | 0.338 | 0.506 | 4.073 | 0.35 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.031 | 0.5 | 1.487 / 70.4 | element 1 |
| 2 | 1.4 | 0.8 | air |  |
| 3 | 147.904 | 0.624713 | 1.51386 / 56.4 | element 2, asphere |
| 4 | 32.489 | d4 | air | asphere |
| 5 | infinity | 0.170371 | air | stop |
| 6 | 2.471 | 0.947441 | 1.6935 / 53.2 | element 3, asphere |
| 7 | -1.374 | 0.45 | 1.78541 / 39.2 | element 4 |
| 8 | -2.662 | d8 | air |  |
| 9 | 23.745 | 0.5 | 1.82114 / 24.1 | element 5, asphere |
| 10 | 2.545 | 1.24006 | air | asphere |
| 11 | -3.977 | 0.50005 | 1.51386 / 56.4 | element 6, asphere |
| 12 | -4 | d12 | air | asphere |
| 13 | infinity | 0.5 | 1.5168 / 64.2 | plate |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -7.2013E-03 | -2.2554E-02 | 1.2307E-02 | -4.5309E-03 |
| 4 | -1.004 | -2.6277E-02 | -2.3169E-02 | 8.856E-03 | -2.7069E-03 |
| 6 | 0.49702 | -2.9441E-02 | 4.5549E-04 | -1.4524E-02 | 9.94E-03 |
| 9 | 0 | 5.245E-02 | -4.8536E-02 | 1.8524E-02 | -1.3847E-01 |
| 10 | 0 | 8.15E-02 | -2.1606E-02 | 2.2104E-01 | -1.9621E-02 |
| 11 | 0 | -5.6342E-02 | -1.5751E-01 | 2.0427E-01 | 2.4562E-03 |
| 12 | 0 | -5.482E-02 | -5.3104E-02 | 2.6962E-02 | 3.4146E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.3 | mm | 0.01 | printed | Embodiment 2, tables 4 to 6 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.35 | mm | 0.0138 | printed | Embodiment 2, tables 4 to 6 in text.md |
| f_2 | focal length | position 2 | 4.5 | mm | 0.01 | printed | Embodiment 2, tables 4 to 6 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.35 | mm | 0.027 | printed | Embodiment 2, tables 4 to 6 in text.md |
| f_3 | focal length | position 3 | 6.44 | mm | 0.01 | printed | Embodiment 2, tables 4 to 6 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0.35 | mm | 0.03864 | printed | Embodiment 2, tables 4 to 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of the variable spaces is printed with rows and columns exchanged: the three numbers
  beside f = 2.3 mm are the space A at the three focal lengths, and so on. Only this way do the
  focal lengths agree and does the image stay in place.
- The table was read by an AI from the text of the patent and traced before it was taken.
