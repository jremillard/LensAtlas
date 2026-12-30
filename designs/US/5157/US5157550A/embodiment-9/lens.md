# Video camera zoom with gradient-index lens, 7 to 21 mm, F/2.8

- lens: US5157550A/embodiment-9
- source: US5157550A
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 8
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
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d8 | d10 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 7 | 2.8 | 31 | 27.662 | 7.058 | 0.5 | 17.055988 |
| 2 | 12 | 2.8 | not given | 1 | 24.162 | 8.936 | 17.055404 |
| 3 | 21 | 2.8 | 10.6 | 0.5 | 0.5 | 16.441 | 17.055649 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -112.6325 | 1.0057 | 1.6968 / 56.49 | element 1 |
| 2 | 12.1148 | 3.653 | air |  |
| 3 | -47.0492 | 1.1821 | 1.6968 / 56.49 | element 2, asphere |
| 4 | 35.1681 | 0.9997 | air |  |
| 5 | -130.6409 | 2.5481 | 1.84666 / 23.78 | element 3 |
| 6 | -20.4926 | d6 | air |  |
| 7 | 20.6117 | 2.7824 | 1.72916 / 54.68 | element 4 |
| 8 | 35.2827 | d8 | air |  |
| 9 | 23.5329 | 5.1967 | gradient 1 | element 5 |
| 10 | -54.6926 | d10 | air |  |
| 11 | 11.2556 | 0.805 | 1.80518 / 25.43 | element 6 |
| 12 | 8.1751 | 0.9 | air |  |
| 13 | infinity | 1.6094 | air | stop |
| 14 | -5.4331 | 1.3044 | 1.80518 / 25.43 | element 7 |
| 15 | -6.429 | 3.2563 | air |  |
| 16 | -264.2006 | 1.8071 | 1.7725 / 49.66 | element 8 |
| 17 | -16.1142 | d17 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 7.2141E-05 | 3.9739E-07 | -4.1865E-10 |

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5875618 | 1.69680 | -1.0464E-04 | 8.1316E-07 |
| 1 | 0.6562725 | 1.69303 | -1.4252E-04 | 5.9519E-07 |
| 1 | 0.4861327 | 1.70537 | -1.6248E-05 | 1.3217E-06 |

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
