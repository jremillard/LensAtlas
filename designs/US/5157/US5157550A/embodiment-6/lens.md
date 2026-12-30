# Video camera zoom with gradient-index lens, 7 to 21 mm, F/2.8

- lens: US5157550A/embodiment-6
- source: US5157550A
- example: Embodiment 6, in text.md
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
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d8 | d10 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 7 | 2.8 | 30.95 | 22.746 | 3.359 | 0.5 | 16.073846 |
| 2 | 12 | 2.8 | not given | 2.27 | 15.78 | 9.328 | 16.075738 |
| 3 | 21 | 2.8 | 10.4 | 0.589 | 1.453 | 19.608 | 16.071077 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -207.868 | 1.0057 | 1.6968 / 56.49 | element 1 |
| 2 | 12.1165 | 3.7256 | air |  |
| 3 | -37.5005 | 1.2666 | 1.6968 / 56.49 | element 2, asphere |
| 4 | 57.4633 | 0.8022 | air |  |
| 5 | -128.8034 | 1.8318 | 1.80518 / 25.43 | element 3 |
| 6 | -23.7042 | d6 | air |  |
| 7 | 38.067 | 2.2482 | 1.72916 / 54.68 | element 4 |
| 8 | 153.3615 | d8 | air |  |
| 9 | 26.4604 | 5.194 | gradient 1 | element 5 |
| 10 | -37.529 | d10 | air |  |
| 11 | infinity | 1.6094 | air | stop |
| 12 | -5.5369 | 1.321 | 1.72916 / 54.68 | element 6 |
| 13 | -6.2037 | 3.5094 | air |  |
| 14 | 306.4568 | 0.8002 | 1.7847 / 26.22 | element 7 |
| 15 | 11.1446 | 1.301 | air |  |
| 16 | 21.1471 | 1.6961 | 1.7725 / 49.66 | element 8 |
| 17 | -15.1468 | d17 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 7.0278E-05 | 3.6792E-07 | -2.902E-09 |

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5875618 | 1.69680 | -3.6146E-05 | 1.7442E-06 |
| 1 | 0.6562725 | 1.69303 | -6.437E-05 | 1.545E-06 |
| 1 | 0.4861327 | 1.70537 | 2.9711E-05 | 2.2089E-06 |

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
