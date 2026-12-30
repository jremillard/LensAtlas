# Video camera zoom with gradient-index lens, 6 to 24 mm, F/2.8

- lens: US5157550A/embodiment-8
- source: US5157550A
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere, gradient index
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6 to 24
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

| position | focal length | F-number | half field (deg) | d5 | d8 | d11 | d12 | d14 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6 | 2.8 | 34.95 | 33.044 | 2.926 | 0.8 | 1.4 | 18.131596 |
| 2 | 12 | 2.8 | not given | 11.647 | 12.228 | 12.895 | 3.095 | 16.436368 |
| 3 | 24 | 2.8 | 9.1 | 2.64 | 5.076 | 29.055 | 6.61 | 12.92156 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -150.2428 | 1.2 | 1.72916 / 54.68 | element 1 |
| 2 | 12.9449 | 2.5028 | air | asphere |
| 3 | 38.8737 | 5.4361 | 1.80518 / 25.43 | element 2 |
| 4 | -20.1239 | 1.0416 | 1.7725 / 49.66 | element 3 |
| 5 | 70.3603 | d5 | air |  |
| 6 | 57.5209 | 7.2517 | 1.72916 / 54.68 | element 4 |
| 7 | -14.2287 | 1 | 1.80518 / 25.43 | element 5 |
| 8 | -64.6672 | d8 | air |  |
| 9 | 42.2352 | 5.0191 | 1.72916 / 54.68 | element 6 |
| 10 | -29.1552 | 0.9025 | 1.80518 / 25.43 | element 7 |
| 11 | -46.6193 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -4.3521 | 3.0076 | gradient 1 | element 8 |
| 14 | -5.7088 | d14 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -6.0947E-05 | -1.4192E-07 | -1.8155E-09 |

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5875618 | 1.72916 | -6.3215E-03 | 1.1343E-05 |
| 1 | 0.6562725 | 1.72510 | -6.3392E-03 | 1.1916E-05 |
| 1 | 0.4861327 | 1.73844 | -6.2803E-03 | 1.0005E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6 | mm | 0.024 | printed | table |
| f_2 | focal length | position 2 | 12 | mm | 0.048 | printed | table |
| f_3 | focal length | position 3 | 24 | mm | 0.096 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
