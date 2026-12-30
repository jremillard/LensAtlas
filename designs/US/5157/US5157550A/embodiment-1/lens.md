# Video camera zoom with gradient-index lens, 7 to 28 mm, F/2.8

- lens: US5157550A/embodiment-1
- source: US5157550A
- example: Embodiment 1, in text.md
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
| 1 | 7 | 2.8 | 31.05 | 26.678 | 0.804 | 0.8 | 13.278102 |
| 2 | 14 | 2.8 | not given | 8.031 | 9.775 | 10.477 | 13.27761 |
| 3 | 28 | 2.8 | 7.75 | 0.504 | 0.502 | 27.276 | 13.27829 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.106 | 1.1017 | 1.6968 / 56.49 | element 1 |
| 2 | 11.4099 | 3.7939 | air | asphere |
| 3 | -21.8892 | 1.1034 | 1.6968 / 56.49 | element 2 |
| 4 | -820.0071 | 0.7349 | air |  |
| 5 | -3281.9987 | 1.8017 | gradient 1 | element 3 |
| 6 | -50.214 | d6 | air |  |
| 7 | 48.7137 | 2.1621 | 1.72916 / 54.68 | element 4 |
| 8 | -75.4351 | d8 | air |  |
| 9 | 25.3157 | 1 | 1.80518 / 25.43 | element 5 |
| 10 | 12.8889 | 5.2047 | 1.6968 / 56.49 | element 6 |
| 11 | -57.1774 | d11 | air |  |
| 12 | infinity | 1.6094 | air | stop |
| 13 | -5.4284 | 1.3157 | 1.72916 / 54.68 | element 7 |
| 14 | -6.3605 | 3.4949 | air |  |
| 15 | 13.6586 | 0.8002 | 1.7847 / 26.22 | element 8, asphere |
| 16 | 5.9188 | 0.9758 | air |  |
| 17 | 10.3754 | 3.5289 | 1.7725 / 49.66 | element 9 |
| 18 | -28.7996 | d18 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -4.281E-05 | -1.9924E-07 | -3.8654E-09 |
| 15 | 0 | 3.9447E-04 | 5.554E-06 | 2.4268E-07 |

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5875618 | 1.80518 | -9.1875E-06 | 1.014E-06 |
| 1 | 0.6562725 | 1.79610 | -9.8228E-06 | 1.105E-06 |
| 1 | 0.4861327 | 1.82776 | -7.7051E-06 | 8.0173E-07 |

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
