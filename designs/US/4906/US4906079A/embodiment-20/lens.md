# Zoom lens with 3 gradient-index lenses, 6 elements, 9.27 to 26.19 mm, f/2.8

- lens: US4906079A/embodiment-20
- source: US4906079A
- example: Embodiment 20 in text.md
- type: zoom lens
- elements: 6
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
has 6 elements. In 3 of them the index changes with the distance from the axis, which saves lenses.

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

| position | focal length | F-number | d2 | d6 | d8 | d19 |
|---|---|---|---|---|---|---|
| 1 | 9.27 | 2.8 | 0.6 | 0.768 | 14.403 | 0.296809 |
| 2 | 15.58 | 2.8 | 7.855 | 1.923 | 5.992 | 0.294567 |
| 3 | 26.19 | 2.8 | 13.643 | 0.779 | 1.348 | 0.289136 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.3013 | 5.1799 | gradient 1 | element 1 |
| 2 | -100.1706 | d2 | air |  |
| 3 | 70.0546 | 0.9 | 1.6968 / 55.52 | element 2 |
| 4 | 8.1452 | 2.4 | air |  |
| 5 | -21.902 | 0.9 | 1.6968 / 55.52 | element 3 |
| 6 | 62.4466 | d6 | air |  |
| 7 | 22.0717 | 2 | 1.84666 / 23.78 | element 4 |
| 8 | 148.7309 | d8 | air |  |
| 9 | infinity | 1.5 | air | stop |
| 10 | 19.0975 | 5.1352 | gradient 2 | element 5 |
| 11 | 12.6685 | 3.5353 | air |  |
| 12 | 50.9677 | 3.0476 | gradient 3 | element 6 |
| 13 | -30.9686 | 2.3069 | air |  |
| 14 | infinity | 8.6 | 1.51633 / 64.15 |  |
| 15 | infinity | 1 | 1.51633 / 64.15 |  |
| 16 | infinity | 4 | 1.54771 / 62.83 |  |
| 17 | infinity | 0.8 | air |  |
| 18 | infinity | 1.7 | 1.51633 / 64.15 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.53996 | -2.3311E-04 | -5.9188E-07 |
| 1 | 0.4358 | 1.55118 | -2.1268E-04 | -9.8274E-08 |
| 2 | 0.5876 | 1.66446 | -5.2947E-03 | -3.1642E-06 |
| 2 | 0.4358 | 1.68853 | -5.3161E-03 | -5.6501E-06 |
| 3 | 0.5876 | 1.6968 | -2.7402E-03 | 2.1366E-05 |
| 3 | 0.4358 | 1.71234 | -2.6139E-03 | 3.0893E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.27 | mm | 0.03708 | printed | Embodiment 20 in text.md |
| f_2 | focal length | position 2 | 15.58 | mm | 0.06232 | printed | Embodiment 20 in text.md |
| f_3 | focal length | position 3 | 26.19 | mm | 0.10476 | printed | Embodiment 20 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the gradient for the d line and the g line (435.8 nm).
- The table was read by an AI from the text of the patent and traced before it was taken.
