# Video camera zoom with gradient-index lenses, 6 to 30 mm, F/2.8

- lens: US5157550A/embodiment-5
- source: US5157550A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere, gradient index
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6 to 30
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for video cameras, by Olympus. It covers a wider angle than was usual, because the first
group is diverging. In two lenses the index changes from the axis to the edge (radial gradient
index), which corrects the color and image errors with fewer lenses.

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
| 1 | 6 | 2.8 | 34.8 | 33.888 | 0.804 | 0.8 | 13.749565 |
| 2 | 14 | 2.8 | not given | 7.011 | 14.514 | 13.967 | 13.749692 |
| 3 | 30 | 2.8 | 7.25 | 0.504 | 0.502 | 34.486 | 13.749134 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.7107 | 1.1017 | 1.6968 / 56.49 | element 1 |
| 2 | 11.6112 | 4.5999 | air | asphere |
| 3 | -27.9183 | 1.1034 | 1.6968 / 56.49 | element 2 |
| 4 | 856.7966 | 0.7986 | air |  |
| 5 | -209.3451 | 1.8017 | 1.80518 / 25.43 | element 3 |
| 6 | -61.3817 | d6 | air |  |
| 7 | 40.0794 | 2.2005 | gradient 1 | element 4 |
| 8 | -688.2678 | d8 | air |  |
| 9 | 26.9091 | 1 | 1.80518 / 25.43 | element 5 |
| 10 | 14.7047 | 5.2047 | 1.6968 / 56.49 | element 6 |
| 11 | -53.985 | d11 | air |  |
| 12 | infinity | 1.6094 | air | stop |
| 13 | -5.499 | 1.3105 | 1.72916 / 54.68 | element 7 |
| 14 | -6.49 | 2.7736 | air |  |
| 15 | 12.9668 | 0.8002 | 1.7847 / 26.22 | element 8, asphere |
| 16 | 6.0277 | 1.1835 | air |  |
| 17 | 10.592 | 2.4004 | gradient 2 | element 9 |
| 18 | -20.4772 | d18 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -5.0209E-05 | -1.0094E-07 | -3.297E-09 |
| 15 | 0 | 4.4808E-04 | -1.3769E-05 | 7.606E-07 |

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5875618 | 1.72916 | -4.1256E-04 | 8.2721E-07 |
| 1 | 0.6562725 | 1.72510 | -4.1448E-04 | 8.5521E-07 |
| 1 | 0.4861327 | 1.73844 | -4.0809E-04 | 7.6187E-07 |
| 2 | 0.5875618 | 1.77250 | 2.3466E-03 | 9.3255E-05 |
| 2 | 0.6562725 | 1.76780 | 2.2933E-03 | 9.0057E-05 |
| 2 | 0.4861327 | 1.78336 | 2.471E-03 | 1.0072E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6 | mm | 0.024 | printed | table |
| f_2 | focal length | position 2 | 14 | mm | 0.056 | printed | table |
| f_3 | focal length | position 3 | 30 | mm | 0.12 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
