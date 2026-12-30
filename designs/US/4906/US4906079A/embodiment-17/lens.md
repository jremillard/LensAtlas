# Zoom lens with 2 gradient-index lenses, 7 elements, 9.27 to 26.19 mm, f/2.8

- lens: US4906079A/embodiment-17
- source: US4906079A
- example: Embodiment 17 in text.md
- type: zoom lens
- elements: 7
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
has 7 elements. In 2 of them the index changes with the distance from the axis, which saves lenses.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d8 | d10 | d21 |
|---|---|---|---|---|---|---|
| 1 | 9.27 | 2.8 | 0.6 | 0.768 | 14.231 | 0.29822 |
| 2 | 15.58 | 2.8 | 7.756 | 1.788 | 6.055 | 0.298591 |
| 3 | 26.19 | 2.8 | 13.472 | 0.779 | 1.348 | 0.298083 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.7575 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 14.5546 | 0.43 | air |  |
| 3 | 15.2637 | 4.9331 | 1.6968 / 55.52 | element 2 |
| 4 | 343.0212 | d4 | air |  |
| 5 | 111.2942 | 0.9 | 1.6968 / 55.52 | element 3 |
| 6 | 8.1452 | 2.4 | air |  |
| 7 | -21.5374 | 0.9 | 1.6968 / 55.52 | element 4 |
| 8 | 57.9375 | d8 | air |  |
| 9 | 21.4667 | 2 | 1.84666 / 23.78 | element 5 |
| 10 | 230.1214 | d10 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 21.4705 | 5.1242 | gradient 1 | element 6 |
| 13 | 14.5666 | 2.606 | air |  |
| 14 | 39.2885 | 3.0059 | gradient 2 | element 7 |
| 15 | -35.5303 | 2.0385 | air |  |
| 16 | infinity | 8.6 | 1.51633 / 64.15 |  |
| 17 | infinity | 1 | 1.51633 / 64.15 |  |
| 18 | infinity | 4 | 1.54771 / 62.83 |  |
| 19 | infinity | 0.8 | air |  |
| 20 | infinity | 1.7 | 1.51633 / 64.15 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.66446 | -5.4385E-03 | -4.8063E-06 |
| 1 | 0.4358 | 1.68853 | -5.439E-03 | -8.3228E-06 |
| 2 | 0.5876 | 1.6968 | -2.1158E-03 | 2.9124E-05 |
| 2 | 0.4358 | 1.71234 | -2.0368E-03 | 4.0633E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.27 | mm | 0.03708 | printed | Embodiment 17 in text.md |
| f_2 | focal length | position 2 | 15.58 | mm | 0.06232 | printed | Embodiment 17 in text.md |
| f_3 | focal length | position 3 | 26.19 | mm | 0.10476 | printed | Embodiment 17 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the gradient for the d line and the g line (435.8 nm).
- The table was read by an AI from the text of the patent and traced before it was taken.
