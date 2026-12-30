# Zoom lens, 9 elements, 36 to 67.9 mm, f/2.8

- lens: US4607918A/embodiment-3
- source: US4607918A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36 to 67.9
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 9 elements with
spherical surfaces only. The focal length is 36 to 67.9 mm at f/2.8. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 2.75 behind surface 10, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d6 | d18 |
|---|---|---|---|
| 1 | 36 | 51.43 | 38.66449 |
| 2 | 67.9 | 1.51 | 58.63941 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.69 | 2.37 | 1.78472 / 25.71 | element 1 |
| 2 | 28.373 | 11.3 | air |  |
| 3 | -87.953 | 1.71 | 1.757 / 47.87 | element 2 |
| 4 | 108.05 | 1.69 | air |  |
| 5 | 59.711 | 6.4 | 1.7847 / 26.22 | element 3 |
| 6 | -162.087 | d6 | air |  |
| 7 | 158.847 | 3.7 | 1.51633 / 64.15 | element 4 |
| 8 | -117.834 | 0.1 | air |  |
| 9 | 25.974 | 6.82 | 1.51633 / 64.15 | element 5 |
| 10 | 97.653 | 0.1 | air |  |
| 11 | 41.687 | 4.5 | 1.54072 / 47.2 | element 6 |
| 12 | 147.91 | 6.61 | air |  |
| 13 | -59.973 | 5.62 | 1.7847 / 26.22 | element 7 |
| 14 | 25.362 | 2.88 | air |  |
| 15 | 64.385 | 7.48 | 1.7725 / 49.66 | element 8 |
| 16 | -25.689 | 2.21 | air |  |
| 17 | -21.628 | 1.5 | 1.71301 / 53.84 | element 9 |
| 18 | -43.593 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 67.9 | mm | 0.272 | printed | Embodiment 3 in text.md |
| f_g1 | focal length, surfaces 1 to 6 |  | -78.16 | mm | 0.3126 | printed | lens table of Embodiment 3 in text.md |
| f_g2 | focal length, surfaces 7 to 18 |  | 48.949 | mm | 0.1958 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- One misprint of the patent text is corrected here: the index of surface 11 is 1.54072, the patent
  text has 1.50472. The Abbe number of 47.2 belongs to a glass with 1.54072. With this number the
  printed focal lengths follow at all positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
