# Video camera zoom with gradient-index lens, 7 to 28 mm, F/2.8

- lens: US5157550A/embodiment-2
- source: US5157550A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere, gradient index
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7 to 28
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
| 1 | 7 | 2.8 | 31.05 | 26.541 | 0.804 | 0.8 | 13.123165 |
| 2 | 14 | 2.8 | not given | 8.003 | 9.72 | 10.422 | 13.12313 |
| 3 | 28 | 2.8 | 7.75 | 0.504 | 0.502 | 27.139 | 13.12277 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.1206 | 1.1017 | 1.6968 / 56.49 | element 1 |
| 2 | 11.453 | 3.789 | air | asphere |
| 3 | -21.1381 | 1.1034 | 1.6968 / 56.49 | element 2 |
| 4 | -789.1964 | 0.7384 | air |  |
| 5 | -3134.7036 | 1.8017 | 1.80518 / 25.43 | element 3 |
| 6 | -49.3024 | d6 | air |  |
| 7 | 48.7609 | 2.2958 | gradient 1 | element 4 |
| 8 | -76.4592 | d8 | air |  |
| 9 | 25.6297 | 1 | 1.80518 / 25.43 | element 5 |
| 10 | 12.726 | 5.2047 | 1.6968 / 56.49 | element 6 |
| 11 | -53.961 | d11 | air |  |
| 12 | infinity | 1.6094 | air | stop |
| 13 | -5.4462 | 1.3173 | 1.72916 / 54.68 | element 7 |
| 14 | -6.3375 | 3.4934 | air |  |
| 15 | 14.0512 | 0.8002 | 1.7847 / 26.22 | element 8, asphere |
| 16 | 5.8979 | 0.9728 | air |  |
| 17 | 10.2265 | 3.9445 | 1.7725 / 49.66 | element 9 |
| 18 | -29.0317 | d18 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -4.4582E-05 | -1.9965E-07 | -3.6764E-09 |
| 15 | 0 | 3.9811E-04 | 7.0555E-06 | 6.39E-08 |

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5875618 | 1.72916 | -8.8401E-05 | 6.2785E-07 |
| 1 | 0.6562725 | 1.72510 | -9.0943E-05 | 6.6914E-07 |
| 1 | 0.4861327 | 1.73844 | -8.2469E-05 | 5.3149E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7 | mm | 0.028 | printed | table |
| f_2 | focal length | position 2 | 14 | mm | 0.056 | printed | table |
| f_3 | focal length | position 3 | 28 | mm | 0.112 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
