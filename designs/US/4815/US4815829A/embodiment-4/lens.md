# Zoom lens, 13 elements, 76.61 to 196.01 mm, f/3.63 to 4.77

- lens: US4815829A/embodiment-4
- source: US4815829A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 76.61 to 196.01
- f_number: 3.63 to 4.77
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Telephoto zoom lens system". It has 13
elements with spherical surfaces only. The focal length is 76.61 to 196.01 mm at f/3.63 to 4.77. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 17. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d3 | d10 | d23 |
|---|---|---|---|---|---|
| 1 | 76.61 | 3.63 | 1.66 | 24.85 | 43.64848 |
| 2 | 121.44 | not given | 29.1 | 14.77 | 46.41695 |
| 3 | 196.01 | 4.77 | 41.72 | 1.5 | 59.26943 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.791 | 2.74 | 1.7618 / 27.11 | element 1 |
| 2 | 44.907 | 11.18 | 1.61484 / 51.17 | element 2 |
| 3 | -332.153 | d3 | air |  |
| 4 | -245.866 | 1.9 | 1.79952 / 42.24 | element 3 |
| 5 | 104.662 | 3.33 | air |  |
| 6 | -64.998 | 1.55 | 1.713 / 53.84 | element 4 |
| 7 | 53.723 | 1.45 | air |  |
| 8 | 51.766 | 4.49 | 1.80518 / 25.43 | element 5 |
| 9 | -120.489 | 1.55 | 1.7725 / 49.66 | element 6 |
| 10 | 112.072 | d10 | air |  |
| 11 | 185.508 | 3.47 | 1.713 / 53.84 | element 7 |
| 12 | -98.371 | 0.02 | air |  |
| 13 | 49.147 | 7.09 | 1.51633 / 64.15 | element 8 |
| 14 | -65.532 | 1.88 | 1.7847 / 26.22 | element 9 |
| 15 | 138.949 | 0.3 | air |  |
| 16 | 36.586 | 4.92 | 1.51633 / 64.15 | element 10 |
| 17 | 160.651 | 29.41 | air |  |
| 18 | 78.472 | 5.04 | 1.60717 / 40.26 | element 11 |
| 19 | -81.828 | 5.1 | air |  |
| 20 | -25.74 | 1.7 | 1.7725 / 49.66 | element 12 |
| 21 | -425.4833 | 1.2 | air |  |
| 22 | 597.165 | 3 | 1.60717 / 40.26 | element 13 |
| 23 | -257.886 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 76.61 | mm | 0.306 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 121.44 | mm | 0.486 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 196.01 | mm | 0.784 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts the aperture stop in the third lens group, claim 2 between its front and rear
  subgroups, which is the long space behind surface 17. The distance is not printed.
- The text prints the values of the three positions without spaces between them; they were separated
  by hand, and all focal lengths follow.
- The first radius is printed as 33.791. With 83.791, one digit changed, all three focal lengths
  follow to 0.02 % (other embodiments have 84 to 87).
- The table was read by an AI from the text of the patent and traced before it was taken.
