# Zoom lens with 4 gradient-index lenses, 4 elements, 9.27 to 26.18 mm, f/2.8

- lens: US4906079A/embodiment-22
- source: US4906079A
- example: Embodiment 22 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.27 to 26.18
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. for video cameras from the patent "Zoom lens system". It
has 4 elements. In 4 of them the index changes with the distance from the axis, which saves lenses.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d2 | d4 | d6 | d15 |
|---|---|---|---|---|---|---|
| 1 | 9.27 | 2.8 | 1.249 | 2.522 | 14.702 | 0.300622 |
| 2 | 15.59 | 2.8 | 8.717 | 4.365 | 5.391 | 0.300557 |
| 3 | 26.18 | 2.8 | 14.634 | 2.507 | 1.332 | 0.300622 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.1086 | 5.4001 | gradient 1 | element 1 |
| 2 | -166.7961 | d2 | air |  |
| 3 | -35.2692 | 1.72221 | gradient 2 | element 2 |
| 4 | 7.999 | d4 | air |  |
| 5 | 12.7223 | 1.1182 | gradient 3 | element 3 |
| 6 | 20 | d6 | air |  |
| 7 | infinity | 1.5 | air | stop |
| 8 | 64.3946 | 20.6374 | gradient 4 | element 4 |
| 9 | -21.1318 | 4.0371 | air |  |
| 10 | infinity | 8.6 | 1.51633 / 64.15 |  |
| 11 | infinity | 1 | 1.51633 / 64.15 |  |
| 12 | infinity | 4 | 1.54771 / 62.83 |  |
| 13 | infinity | 0.8 | air |  |
| 14 | infinity | 1.7 | 1.51633 / 64.15 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.65844 | -2.5489E-04 | -4.4254E-07 |
| 1 | 0.4358 | 1.67471 | -2.0251E-04 | -3.8094E-07 |
| 2 | 0.5876 | 1.72916 | -1.308E-03 | -3.9883E-06 |
| 2 | 0.4358 | 1.7457 | -1.462E-03 | -6.5157E-06 |
| 3 | 0.5876 | 1.71736 | -7.5575E-04 | -2.96E-05 |
| 3 | 0.4358 | 1.74915 | -9.9045E-04 | -1.2303E-05 |
| 4 | 0.5876 | 1.755 | -9.953E-04 | 9.1162E-07 |
| 4 | 0.4358 | 1.77296 | -9.7698E-04 | 1.1575E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.27 | mm | 0.03708 | printed | Embodiment 22 in text.md |
| f_2 | focal length | position 2 | 15.59 | mm | 0.06236 | printed | Embodiment 22 in text.md |
| f_3 | focal length | position 3 | 26.18 | mm | 0.10472 | printed | Embodiment 22 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the gradient for the d line and the g line (435.8 nm).
- The table was read by an AI from the text of the patent and traced before it was taken.
