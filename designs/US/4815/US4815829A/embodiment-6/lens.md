# Zoom lens, 12 elements, 72.45 to 202.64 mm, f/3.63 to 5

- lens: US4815829A/embodiment-6
- source: US4815829A
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.45 to 202.64
- f_number: 3.63 to 5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Telephoto zoom lens system". It has 12
elements with spherical surfaces only. The focal length is 72.45 to 202.64 mm at f/3.63 to 5. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 18. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d3 | d11 | d22 |
|---|---|---|---|---|---|
| 1 | 72.45 | 3.63 | 1.5 | 23.89 | 41.80035 |
| 2 | 121.24 | not given | 30.63 | 13.84 | 47.28442 |
| 3 | 202.64 | 5 | 42.4 | 1.39 | 66.86914 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.279 | 2.58 | 1.7618 / 27.11 | element 1 |
| 2 | 45.557 | 10.69 | 1.61484 / 51.17 | element 2 |
| 3 | -332.467 | d3 | air |  |
| 4 | -578.645 | 1.93 | 1.79952 / 42.24 | element 3 |
| 5 | 79.111 | 3.05 | air |  |
| 6 | -51.36 | 1.7 | 1.713 / 53.84 | element 4 |
| 7 | 97.923 | 1.45 | air |  |
| 8 | 72.884 | 4.78 | 1.78472 / 25.68 | element 5 |
| 9 | -61.927 | 1.3 | air |  |
| 10 | -59.306 | 2.03 | 1.7725 / 49.66 | element 6 |
| 11 | 134.616 | d11 | air |  |
| 12 | -201.483 | 3.74 | 1.713 / 53.84 | element 7 |
| 13 | -50.506 | 0.1 | air |  |
| 14 | 57.135 | 7.02 | 1.51633 / 64.15 | element 8 |
| 15 | -48.734 | 1.88 | 1.78472 / 25.71 | element 9 |
| 16 | -2648.602 | 0.3 | air |  |
| 17 | 28.927 | 5.26 | 1.51633 / 64.15 | element 10 |
| 18 | 60.932 | 41.8 | air |  |
| 19 | -18.974 | 1.7 | 1.7725 / 49.66 | element 11 |
| 20 | -36.121 | 0.5 | air |  |
| 21 | 1495.492 | 4.3 | 1.60342 / 38.01 | element 12 |
| 22 | -54.786 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.45 | mm | 0.29 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 121.24 | mm | 0.485 | printed | Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 202.64 | mm | 0.811 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts the aperture stop in the third lens group, claim 2 between its front and rear
  subgroups, which is the long space behind surface 18. The distance is not printed.
- The text prints the values of the three positions without spaces between them; they were separated
  by hand, and all focal lengths follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
