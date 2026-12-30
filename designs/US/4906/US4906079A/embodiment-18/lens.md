# Zoom lens with 2 gradient-index lenses, 7 elements, 9.27 to 26.08 mm, f/2.8

- lens: US4906079A/embodiment-18
- source: US4906079A
- example: Embodiment 18 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.27 to 26.08
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. for video cameras from the patent "Zoom lens system". It
has 7 elements. In 2 of them the index changes with the distance from the axis, which saves lenses.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d2 | d6 | d8 | d21 |
|---|---|---|---|---|---|---|
| 1 | 9.27 | 2.8 | 0.6 | 0.788 | 17.045 | 0.299986 |
| 2 | 15.58 | 2.8 | 9.202 | 1.642 | 7.588 | 0.300397 |
| 3 | 26.08 | 2.8 | 16.294 | 0.807 | 1.332 | 0.299868 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.995 | 4.8299 | gradient 1 | element 1 |
| 2 | -213.274 | d2 | air |  |
| 3 | 93.6352 | 0.9 | 1.54771 / 62.83 | element 2 |
| 4 | 8 | 2.5 | air |  |
| 5 | -33.5473 | 0.9 | 1.54771 / 62.83 | element 3 |
| 6 | 17.121 | d6 | air |  |
| 7 | 13.9993 | 2 | 1.84666 / 23.78 | element 4 |
| 8 | 40.4987 | d8 | air |  |
| 9 | infinity | 1.5 | air | stop |
| 10 | 9.7334 | 2.495 | 1.834 / 37.16 | element 5 |
| 11 | -17.5184 | 0.2844 | air |  |
| 12 | -13.1147 | 0.9 | 1.84666 / 23.78 | element 6 |
| 13 | 11.3479 | 3.2271 | air |  |
| 14 | 24.6678 | 3.2489 | gradient 2 | element 7 |
| 15 | -13.205 | 3.731 | air |  |
| 16 | infinity | 8.6 | 1.51633 / 64.15 |  |
| 17 | infinity | 1 | 1.51633 / 64.15 |  |
| 18 | infinity | 4 | 1.54771 / 62.83 |  |
| 19 | infinity | 0.8 | air |  |
| 20 | infinity | 1.7 | 1.51633 / 64.15 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.63854 | -1.437E-04 | -1.0848E-07 |
| 1 | 0.4358 | 1.65292 | -1.0417E-04 | -7.7477E-09 |
| 2 | 0.5876 | 1.58313 | -2.1099E-03 | -5.2428E-06 |
| 2 | 0.4358 | 1.59529 | -2.2045E-03 | -9.2205E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.27 | mm | 0.041715 | printed | Embodiment 18 in text.md |
| f_2 | focal length | position 2 | 15.58 | mm | 0.07011 | printed | Embodiment 18 in text.md |
| f_3 | focal length | position 3 | 26.08 | mm | 0.11736 | printed | Embodiment 18 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the gradient for the d line and the g line (435.8 nm).
- The longest focal length is printed as 26.08; the table gives 26.191. The sister embodiments print
  26.19, so it is a misprint; the tolerance is widened for it.
- The table was read by an AI from the text of the patent and traced before it was taken.
