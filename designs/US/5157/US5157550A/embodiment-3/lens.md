# Video camera zoom with gradient-index lens, 7 to 21 mm, F/2.8

- lens: US5157550A/embodiment-3
- source: US5157550A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere, gradient index
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7 to 21
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for video cameras, by Olympus. It covers a wider angle than was usual, because the first
group is diverging. In one lens the index changes from the axis to the edge (radial gradient index),
which corrects the color and image errors with fewer lenses.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Gradient index: n(r) = N0 + N1 r² + N2 r⁴ + N3 r⁶ in the material, where r is the distance from
  the axis.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d8 | d11 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 7 | 2.8 | 31 | 22.384 | 1.873 | 0.3 | 16.269021 |
| 2 | 12 | 2.8 | not given | 4.307 | 10.599 | 9.652 | 16.267636 |
| 3 | 21 | 2.8 | 10.4 | 0.536 | 1.376 | 22.646 | 16.267987 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -346.3168 | 1.1017 | 1.6968 / 56.49 | element 1, asphere |
| 2 | 12.5159 | 3.7467 | air |  |
| 3 | -25.4402 | 1.1034 | 1.6968 / 56.49 | element 2 |
| 4 | 105.9417 | 0.7617 | air |  |
| 5 | 138.5318 | 1.8017 | 1.80518 / 25.43 | element 3 |
| 6 | -31.3951 | d6 | air |  |
| 7 | 43.5604 | 2.2251 | 1.72916 / 54.68 | element 4 |
| 8 | 186.1387 | d8 | air |  |
| 9 | 24.6967 | 1 | 1.80518 / 25.43 | element 5 |
| 10 | 13.7953 | 5.2047 | gradient 1 | element 6 |
| 11 | -38.8991 | d11 | air |  |
| 12 | infinity | 1.6094 | air | stop |
| 13 | -5.4704 | 1.3256 | 1.72916 / 54.68 | element 7 |
| 14 | -6.2248 | 3.5472 | air |  |
| 15 | -982.0483 | 0.8002 | 1.7847 / 26.22 | element 8 |
| 16 | 10.8908 | 1.3173 | air |  |
| 17 | 18.253 | 1.6961 | 1.7725 / 49.66 | element 9 |
| 18 | -13.7688 | d18 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 5.418E-05 | -1.2424E-07 | -1.4574E-10 |

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5875618 | 1.69680 | -4.8643E-05 | 8.2443E-07 |
| 1 | 0.6562725 | 1.69303 | -6.2004E-05 | 6.8251E-07 |
| 1 | 0.4861327 | 1.70537 | -1.7467E-05 | 1.1556E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7 | mm | 0.028 | printed | table |
| f_2 | focal length | position 2 | 12 | mm | 0.048 | printed | table |
| f_3 | focal length | position 3 | 21 | mm | 0.084 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
