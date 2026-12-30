# Video camera zoom with gradient-index lens, 6 to 18 mm, F/2.8

- lens: US5157550A/embodiment-4
- source: US5157550A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere, gradient index
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6 to 18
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

| position | focal length | F-number | half field (deg) | d6 | d8 | d11 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 6 | 2.8 | 35.25 | 20.993 | 5.204 | 0.763 | 15.016061 |
| 2 | 10 | 2.8 | not given | 6.188 | 10.436 | 10.337 | 15.016039 |
| 3 | 18 | 2.8 | 11.95 | 1.256 | 0.51 | 25.194 | 15.016352 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -89.8524 | 1.1017 | 1.6968 / 56.49 | element 1 |
| 2 | 10.7856 | 4.4483 | air | asphere |
| 3 | -4994.8129 | 1.1034 | 1.6968 / 56.49 | element 2 |
| 4 | 101.8038 | 1 | air |  |
| 5 | -57.3067 | 1.8017 | 1.80518 / 25.43 | element 3 |
| 6 | -28.5793 | d6 | air |  |
| 7 | 32.7861 | 2.2005 | 1.72916 / 54.68 | element 4 |
| 8 | 129.2445 | d8 | air |  |
| 9 | 23.3425 | 1 | 1.80518 / 25.43 | element 5 |
| 10 | 13.0179 | 5.2047 | 1.6968 / 56.49 | element 6 |
| 11 | -60.6437 | d11 | air |  |
| 12 | infinity | 1.6094 | air | stop |
| 13 | -4.9043 | 1.0024 | 1.72916 / 54.68 | element 7, asphere |
| 14 | -6.9744 | 2.3912 | air |  |
| 15 | 102.9088 | 2.4417 | gradient 1 | element 8 |
| 16 | -14.4377 | d16 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -1.3802E-04 | -1.758E-07 | -5.3772E-09 |
| 13 | 0 | 8.951E-04 | -1.9456E-05 | 2.6833E-06 |

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5875618 | 1.77250 | -8.6409E-04 | 1.0426E-04 |
| 1 | 0.6562725 | 1.76780 | -9.5242E-04 | 1.0271E-04 |
| 1 | 0.4861327 | 1.78336 | -6.5799E-04 | 1.0788E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6 | mm | 0.024 | printed | table |
| f_2 | focal length | position 2 | 10 | mm | 0.04 | printed | table |
| f_3 | focal length | position 3 | 18 | mm | 0.072 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
