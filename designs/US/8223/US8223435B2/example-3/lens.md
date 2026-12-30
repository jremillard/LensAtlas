# Projection zoom lens, 16 elements, 1 to 2.1 mm

- lens: US8223435B2/example-3
- source: US8223435B2
- example: Example 3, in text.md
- type: projection lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.1
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Zoom lens for projection and projection-type
display device". It has 16 elements with 6 aspheric surfaces. The focal length is 1 to 2.1 mm. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 13. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d9 | d12 | d14 | d24 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | not given | not given | 0.581 | 2.264 | 0.375 | 0.345 | 0.023 | -0.001083167 |
| 2 | 1.54 | not given | not given | 0.302 | 1.218 | 1.019 | 0.142 | 0.907 | -0.01165239 |
| 3 | 2.1 | not given | not given | 0.293 | 0.04 | 1.269 | 0.147 | 1.838 | -0.02354618 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.906 | 0.224 | 1.491 / 57.6 | asphere |
| 2 | -3.029 | 0.319 | air | asphere |
| 3 | -8.748 | 0.094 | 1.8081 / 22.8 |  |
| 4 | 3.432 | 0.088 | 1.5163 / 64.1 |  |
| 5 | 1.28 | 0.444 | air |  |
| 6 | -2.967 | 0.078 | 1.497 / 81.5 |  |
| 7 | 4.062 | d7 | air |  |
| 8 | 4.475 | 0.265 | 1.8052 / 25.4 |  |
| 9 | -4.109 | d9 | air |  |
| 10 | 2.702 | 0.212 | 1.6477 / 33.8 |  |
| 11 | -2.166 | 0.058 | 1.8052 / 25.4 |  |
| 12 | -4.573 | d12 | air |  |
| 13 | -1.657 | 0.052 | 1.7725 / 49.6 |  |
| 14 | 19.873 | d14 | air |  |
| 15 | -4.013 | 0.217 | 1.5686 / 58.6 | asphere |
| 16 | -1.271 | 0.009 | air | asphere |
| 17 | 14.624 | 0.059 | 1.8061 / 33.3 |  |
| 18 | 1.529 | 0.35 | 1.497 / 81.5 |  |
| 19 | -1.381 | 0.038 | air |  |
| 20 | -1.139 | 0.07 | 1.8061 / 40.9 |  |
| 21 | 2.434 | 0.344 | 1.497 / 81.5 |  |
| 22 | -2.202 | 0.01 | air |  |
| 23 | 6.144 | 0.477 | 1.497 / 81.5 |  |
| 24 | -1.396 | d24 | air |  |
| 25 | -4.553 | 0.156 | 1.491 / 57.6 | asphere |
| 26 | -52.392 | 0.014 | air | asphere |
| 27 | -8.957 | 0.205 | 1.8052 / 25.4 |  |
| 28 | -2.688 | 1.874 | air |  |
| 29 | infinity | 1.69 | 1.5163 / 64.1 | plane plate |
| 30 | infinity | d30 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2.41481 | -1.95122E-02 | 3.89318E-01 | -2.21177E-01 | -3.72573E-02 | 7.86534E-02 | 6.17284E-03 | -2.05624E-02 | -4.12282E-03 | 8.34529E-03 | -1.68025E-03 |
| 2 | 0.21545 | -1.7442E-02 | 3.62126E-01 | -2.43184E-01 | 2.01088E-02 | 2.09668E-02 | 3.59892E-03 | -2.28955E-03 | -1.2432E-03 | 1.48309E-03 | -1.05939E-03 |
| 15 | 0 | 0 | -8.69374E-02 | 0 | -8.76185E-02 | 0 | -2.00536E-01 | 0 | 4.65857E-01 | 0 | 0 |
| 16 | 0 | 0 | -5.0233E-02 | 0 | -3.01175E-02 | 0 | -2.62216E-01 | 0 | 3.90774E-01 | 0 | 0 |
| 25 | 0 | 0 | -2.00762E-01 | 1.77669E-02 | 7.8307E-02 | 5.11123E-03 | -1.8902E-02 | 9.68672E-04 | -1.41954E-03 | 0 | 0 |
| 26 | 0 | 0 | -1.81453E-01 | 3.27399E-02 | 6.63067E-02 | 1.68995E-02 | -1.64092E-02 | -2.47189E-02 | 1.39104E-02 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 5 |
| f_2 | focal length | position 2 | 1.54 | mm | 0.00616 | printed | Table 5 |
| f_3 | focal length | position 3 | 2.1 | mm | 0.0084 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. Rays that leave the display parallel to
  the axis cross the axis near this place, and with the stop at this surface the picture is sharp at
  every position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
