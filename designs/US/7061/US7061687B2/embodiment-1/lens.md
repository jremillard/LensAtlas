# Zoom lens, 6 elements, 2.3 to 6.44 mm

- lens: US7061687B2/embodiment-1
- source: US7061687B2
- example: Embodiment 1, tables 1 to 3 in text.md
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
| 1 | 2.3 | 3.501 | 0.792 | 0.75 | 0.35 |
| 2 | 4.5 | 1.713 | 0.992 | 2.338 | 0.35 |
| 3 | 6.44 | 0.867 | 1.46 | 2.716 | 0.35 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.636 | 0.5 | 1.5168 / 64.2 | element 1 |
| 2 | 1.4 | 0.6 | air |  |
| 3 | 3.033 | 0.5 | 1.52996 / 55.9 | element 2, asphere |
| 4 | 1.852 | d4 | air | asphere |
| 5 | infinity | 0.17 | air | stop |
| 6 | 2.178 | 0.97 | 1.6935 / 53.2 | element 3, asphere |
| 7 | -1.846 | 0.45 | 1.7552 / 27.5 | element 4 |
| 8 | -3.157 | d8 | air |  |
| 9 | -4.373 | 0.5 | 1.82114 / 24.1 | element 5, asphere |
| 10 | 9.706 | 1.22 | air | asphere |
| 11 | -3.495 | 0.5 | 1.52996 / 55.9 | element 6, asphere |
| 12 | -4.623 | d12 | air | asphere |
| 13 | infinity | 0.5 | 1.5168 / 64.2 | plate |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.3522E-03 | -1.9542E-03 | 4.5872E-04 | -4.0448E-04 |
| 4 | -1.004 | 4.9833E-03 | -2.2764E-02 | 1.1914E-02 | -6.5788E-03 |
| 6 | 0.89352 | -2.4343E-02 | -1.1284E-02 | 3.6955E-03 | -3.8957E-03 |
| 9 | 0 | -3.7955E-02 | -4.5301E-02 | 3.9854E-01 | -3.5193E-01 |
| 10 | 0 | 4.0338E-03 | -6.8512E-02 | 5.0097E-01 | -3.2677E-01 |
| 11 | 0 | -7.5311E-03 | -1.3475E-01 | 1.9807E-01 | -3.2229E-02 |
| 12 | 0 | -2.7873E-02 | 2.4173E-02 | -4.7793E-02 | 4.1961E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.3 | mm | 0.01 | printed | Embodiment 1, tables 1 to 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.35 | mm | 0.0138 | printed | Embodiment 1, tables 1 to 3 in text.md |
| f_2 | focal length | position 2 | 4.5 | mm | 0.01 | printed | Embodiment 1, tables 1 to 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.35 | mm | 0.027 | printed | Embodiment 1, tables 1 to 3 in text.md |
| f_3 | focal length | position 3 | 6.44 | mm | 0.01 | printed | Embodiment 1, tables 1 to 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0.35 | mm | 0.03864 | printed | Embodiment 1, tables 1 to 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of the variable spaces is printed with rows and columns exchanged: the three numbers
  beside f = 2.3 mm are the space A at the three focal lengths, and so on. Only this way do the
  focal lengths agree and does the image stay in place.
- The table was read by an AI from the text of the patent and traced before it was taken.
