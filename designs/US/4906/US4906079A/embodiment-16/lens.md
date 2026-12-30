# Zoom lens with a gradient-index lens, 8 elements, 9.27 to 26.19 mm, f/2.8

- lens: US4906079A/embodiment-16
- source: US4906079A
- example: Embodiment 16 in text.md
- type: zoom lens
- elements: 8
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
has 8 elements. In one of them the index changes with the distance from the axis, which saves
lenses.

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

| position | focal length | F-number | d2 | d6 | d8 | d23 |
|---|---|---|---|---|---|---|
| 1 | 9.27 | 2.8 | 0.6 | 0.788 | 14.421 | 0.300062 |
| 2 | 15.58 | 2.8 | 7.789 | 1.404 | 6.616 | 0.299927 |
| 3 | 26.19 | 2.8 | 13.67 | 0.807 | 1.332 | 0.299883 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.5988 | 5.5897 | gradient 1 | element 1 |
| 2 | -200 | d2 | air |  |
| 3 | 70.4187 | 0.9 | 1.6968 / 55.52 | element 2 |
| 4 | 8 | 2.4 | air |  |
| 5 | -40.8475 | 0.9 | 1.6968 / 55.52 | element 3 |
| 6 | 15.2932 | d6 | air |  |
| 7 | 14.3709 | 2 | 1.84666 / 23.78 | element 4 |
| 8 | 121.6728 | d8 | air |  |
| 9 | infinity | 1.5 | air | stop |
| 10 | 10.805 | 4.3707 | 1.7495 / 35.27 | element 5 |
| 11 | -14.58 | 0.2977 | air |  |
| 12 | -10.6054 | 1 | 1.84666 / 23.78 | element 6 |
| 13 | 12 | 2.6293 | air |  |
| 14 | 66.8497 | 3.0467 | 1.6968 / 55.52 | element 7 |
| 15 | -12.2033 | 0.15 | air |  |
| 16 | 44.1101 | 1.8151 | 1.6779 / 55.33 | element 8 |
| 17 | -47.4916 | 5.404 | air |  |
| 18 | infinity | 8.6 | 1.51633 / 64.15 |  |
| 19 | infinity | 1 | 1.51633 / 64.15 |  |
| 20 | infinity | 4 | 1.54771 / 62.83 |  |
| 21 | infinity | 0.8 | air |  |
| 22 | infinity | 1.7 | 1.51633 / 64.15 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.62041 | -2.1472E-04 | -3.4271E-07 |
| 1 | 0.4358 | 1.63316 | -1.8117E-04 | -1.7399E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.27 | mm | 0.03708 | printed | Embodiment 16 in text.md |
| f_2 | focal length | position 2 | 15.58 | mm | 0.06232 | printed | Embodiment 16 in text.md |
| f_3 | focal length | position 3 | 26.19 | mm | 0.10476 | printed | Embodiment 16 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the gradient for the d line and the g line (435.8 nm).
- In the table of surfaces the first element has only its index on the axis, 1.62041; the list below
  the table shows that it is a gradient lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
