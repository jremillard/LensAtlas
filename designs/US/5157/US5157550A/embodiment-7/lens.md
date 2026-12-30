# Video camera zoom with gradient-index lens, 7 to 21 mm, F/2.8

- lens: US5157550A/embodiment-7
- source: US5157550A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 7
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
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d6 | d8 | d12 |
|---|---|---|---|---|---|---|---|
| 1 | 7 | 2.8 | 31.1 | 35.226 | 0.8 | 0.53 | 16.870935 |
| 2 | 12 | 2.8 | not given | 17.197 | 7.565 | 6.402 | 16.870701 |
| 3 | 21 | 2.8 | 10.5 | 7.844 | 0.811 | 15.928 | 16.869813 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 139.2704 | 4.4 | 1.72825 / 28.46 | element 1, asphere |
| 2 | -20.7046 | 1.2049 | 1.72916 / 54.68 | element 2 |
| 3 | 13.4437 | d3 | air |  |
| 4 | 37.5049 | 3.8033 | 1.72916 / 54.68 | element 3 |
| 5 | -16.2306 | 1 | 1.80518 / 25.43 | element 4 |
| 6 | -124.0325 | d6 | air |  |
| 7 | 29.3692 | 3.9 | 1.6968 / 56.49 | element 5 |
| 8 | -44.6011 | d8 | air |  |
| 9 | infinity | 2.7053 | air | stop |
| 10 | -5.1791 | 0.8119 | 1.80518 / 25.43 | element 6 |
| 11 | -7.1518 | 1.5738 | gradient 1 | element 7 |
| 12 | -6.0203 | d12 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.3273E-05 | 9.1628E-09 | -1.3678E-10 |

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5875618 | 1.77250 | -6.1681E-03 | -2.2401E-05 |
| 1 | 0.6562725 | 1.76780 | -6.1479E-03 | -2.2829E-05 |
| 1 | 0.4861327 | 1.78337 | -6.2152E-03 | -2.1402E-05 |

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
