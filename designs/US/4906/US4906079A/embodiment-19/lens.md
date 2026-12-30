# Zoom lens with 2 gradient-index lenses, 7 elements, 9.27 to 26.2 mm, f/2.8

- lens: US4906079A/embodiment-19
- source: US4906079A
- example: Embodiment 19 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.27 to 26.2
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
| 1 | 9.27 | 2.8 | 0.6 | 0.788 | 14.399 | 0.29899 |
| 2 | 15.58 | 2.8 | 7.766 | 1.372 | 6.65 | 0.297635 |
| 3 | 26.2 | 2.8 | 13.648 | 0.807 | 1.332 | 0.294711 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.2224 | 5.7006 | gradient 1 | element 1 |
| 2 | -220.8913 | d2 | air |  |
| 3 | 61.6088 | 0.9 | 1.6968 / 55.52 | element 2 |
| 4 | 8 | 2.4 | air |  |
| 5 | -36.1472 | 0.9 | 1.6968 / 55.52 | element 3 |
| 6 | 14.7621 | d6 | air |  |
| 7 | 14.0226 | 2 | 1.84666 / 23.78 | element 4 |
| 8 | 133.2381 | d8 | air |  |
| 9 | infinity | 1.5 | air | stop |
| 10 | 12.2172 | 4.9257 | gradient 2 | element 5 |
| 11 | 11.4461 | 2.6293 | air |  |
| 12 | -7594.3106 | 6.4805 | 1.6968 / 55.52 | element 6 |
| 13 | -13.3491 | 0.15 | air |  |
| 14 | 60.8466 | 1.8151 | 1.6779 / 55.33 | element 7 |
| 15 | -57.4408 | 5.3033 | air |  |
| 16 | infinity | 8.6 | 1.51633 / 64.15 |  |
| 17 | infinity | 1 | 1.51633 / 64.15 |  |
| 18 | infinity | 4 | 1.54771 / 62.83 |  |
| 19 | infinity | 0.8 | air |  |
| 20 | infinity | 1.7 | 1.51633 / 64.15 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.697 | -2.285E-04 | -3.0009E-07 |
| 1 | 0.4358 | 1.71513 | -1.9111E-04 | -1.234E-07 |
| 2 | 0.5876 | 1.7495 | -5.3487E-04 | 2.1895E-05 |
| 2 | 0.4358 | 1.77702 | -2.6069E-04 | 2.087E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.27 | mm | 0.03708 | printed | Embodiment 19 in text.md |
| f_2 | focal length | position 2 | 15.58 | mm | 0.06232 | printed | Embodiment 19 in text.md |
| f_3 | focal length | position 3 | 26.2 | mm | 0.1048 | printed | Embodiment 19 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the gradient for the d line and the g line (435.8 nm).
- The table was read by an AI from the text of the patent and traced before it was taken.
