# Zoom lens with a diffractive surface, 4.5 to 25.7 mm, f/1.85 to 2.65

- lens: US5872658A/embodiment-2
- source: US5872658A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.5 to 25.7
- f_number: 1.85 to 2.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta for a small image sensor. The back of the second group carries a thin layer
of resin with fine rings (a diffractive surface) that takes away color fringes.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ and so on, in mm, at the design
  wavelength of 587.6 nm, first order. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 | d12 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 4.5 | 1.85 | not given | 0.63 | 9.358 | 3.738 | 1.938072 |
| 2 | 12 | 2.14 | not given | 5.04 | 4.629 | 1.938 | 3.39293 |
| 3 | 25.7 | 2.65 | not given | 7.605 | 1.882 | 3.738 | 0.5214643 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.468 | 0.8 | 1.80518 / 25.5 | element 1 |
| 2 | 11.183 | 2.5 | 1.60311 / 60.7 | element 2 |
| 3 | -69.566 | 0.14 | air |  |
| 4 | 10.553 | 1.6 | 1.8042 / 46.5 | element 3 |
| 5 | 38.408 | d5 | air |  |
| 6 | 21.894 | 0.375 | 1.883 / 40.8 | element 4 |
| 7 | 4.176 | 1.909 | air |  |
| 8 | -4.673 | 0.3 | 1.51742 / 52.2 | element 5 |
| 9 | -10.56 | d9 | air | diffractive, asphere |
| 10 | infinity | 0.9 | air | stop |
| 11 | 7.385 | 1.832 | 1.58913 / 61.3 | element 6, asphere |
| 12 | -63.847 | d12 | air |  |
| 13 | 11.809 | 0.374 | 1.84666 / 23.8 | element 7 |
| 14 | 4.833 | 0.188 | air |  |
| 15 | 5.535 | 2.808 | 1.58913 / 61.3 | element 8 |
| 16 | -8.788 | 3.74 | air | asphere |
| 17 | infinity | 4.87 | 1.5168 / 64.2 | glass block |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -1.2232E-03 | 2.4689E-05 | -7.5723E-06 | 0 |
| 11 | 0 | -7.34653E-04 | 1.11807E-05 | 2.62261E-07 | -6.2121E-08 |
| 16 | 0 | -2.17943E-04 | 9.27535E-05 | -1.44048E-05 | 5.34841E-07 |

Diffractive surface:

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 9 | 5.830900e-03 | 1.200000e-05 | 3.164800e-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5 | mm | 0.018 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 12 | mm | 0.048 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 25.7 | mm | 0.103 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Added after a second look at the text: the aspheric terms that the first reading had lost (surface
  9, which also carries the diffractive structure: A4, A6, A8).
- The table was read by an AI from the text of the patent and traced before it was taken.
