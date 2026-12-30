# Zoom lens with 2 gradient-index lenses, 5 elements, 9.27 to 26.19 mm, f/2.8

- lens: US4906079A/embodiment-21
- source: US4906079A
- example: Embodiment 21 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.27 to 26.19
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. for video cameras from the patent "Zoom lens system". It
has 5 elements. In 2 of them the index changes with the distance from the axis, which saves lenses.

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

| position | focal length | F-number | d2 | d6 | d8 | d17 |
|---|---|---|---|---|---|---|
| 1 | 9.27 | 2.8 | 0.6 | 0.788 | 14.555 | 0.300969 |
| 2 | 15.58 | 2.8 | 7.813 | 1.223 | 6.908 | 0.300581 |
| 3 | 26.19 | 2.8 | 13.804 | 0.807 | 1.332 | 0.300419 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.2596 | 5.7051 | gradient 1 | element 1 |
| 2 | 177.192 | d2 | air |  |
| 3 | 34.089 | 0.9 | 1.6968 / 55.52 | element 2 |
| 4 | 8 | 2.4 | air |  |
| 5 | -25.8695 | 0.9 | 1.6968 / 55.52 | element 3 |
| 6 | 11.1697 | d6 | air |  |
| 7 | 12.6498 | 2 | 1.84666 / 23.78 | element 4 |
| 8 | 3089.2076 | d8 | air |  |
| 9 | infinity | 1.5 | air | stop |
| 10 | 31.1006 | 16.8264 | gradient 2 | element 5 |
| 11 | -16.0418 | 4.5488 | air |  |
| 12 | infinity | 8.6 | 1.51633 / 64.15 |  |
| 13 | infinity | 1 | 1.51633 / 64.15 |  |
| 14 | infinity | 4 | 1.54771 / 62.83 |  |
| 15 | infinity | 0.8 | air |  |
| 16 | infinity | 1.7 | 1.51633 / 64.15 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.697 | -1.4138E-04 | -1.8334E-07 |
| 1 | 0.4358 | 1.71513 | -7.9091E-05 | 3.8942E-08 |
| 2 | 0.5876 | 1.7495 | -4.9877E-04 | 3.9332E-06 |
| 2 | 0.4358 | 1.77702 | -4.167E-04 | 4.8222E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.27 | mm | 0.03708 | printed | Embodiment 21 in text.md |
| f_2 | focal length | position 2 | 15.58 | mm | 0.06232 | printed | Embodiment 21 in text.md |
| f_3 | focal length | position 3 | 26.19 | mm | 0.10476 | printed | Embodiment 21 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the gradient for the d line and the g line (435.8 nm).
- The table was read by an AI from the text of the patent and traced before it was taken.
