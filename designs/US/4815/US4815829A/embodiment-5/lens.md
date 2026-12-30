# Zoom lens, 12 elements, 72.33 to 192.74 mm, f/3.51 to 5.16

- lens: US4815829A/embodiment-5
- source: US4815829A
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.33 to 192.74
- f_number: 3.51 to 5.16
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Telephoto zoom lens system". It has 12
elements with spherical surfaces only. The focal length is 72.33 to 192.74 mm at f/3.51 to 5.16. The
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
| 1 | 72.33 | 3.51 | 2.01 | 24.85 | 47.55568 |
| 2 | 118.03 | not given | 25.27 | 13.58 | 55.66467 |
| 3 | 192.74 | 5.16 | 38.02 | 1 | 71.39248 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.951 | 2.55 | 1.7552 / 27.51 | element 1 |
| 2 | 44.172 | 10.5 | 1.61484 / 51.17 | element 2 |
| 3 | -281.699 | d3 | air |  |
| 4 | -82.6 | 1.82 | 1.713 / 53.84 | element 3 |
| 5 | 81.394 | 0.72 | air |  |
| 6 | 116.637 | 4.8 | 1.7847 / 26.22 | element 4 |
| 7 | -56.462 | 0.176 | air |  |
| 8 | -103.265 | 1.7 | 1.713 / 53.84 | element 5 |
| 9 | 63.401 | 3.91 | air |  |
| 10 | -36.151 | 1.7 | 1.713 / 53.84 | element 6 |
| 11 | -83.899 | d11 | air |  |
| 12 | -141.456 | 3.6 | 1.713 / 53.84 | element 7 |
| 13 | -72.255 | 0.1 | air |  |
| 14 | 61.298 | 6.5 | 1.51633 / 64.15 | element 8 |
| 15 | -39.63 | 1.8 | 1.7847 / 26.22 | element 9 |
| 16 | -173.788 | 0.3 | air |  |
| 17 | 31.344 | 4.5 | 1.48749 / 70.2 | element 10 |
| 18 | 105.675 | 29.41 | air |  |
| 19 | 59.322 | 6 | 1.61293 / 37 | element 11 |
| 20 | -132.338 | 5.77 | air |  |
| 21 | -24.874 | 1.7 | 1.7725 / 49.66 | element 12 |
| 22 | -96.444 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.33 | mm | 0.289 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 118.03 | mm | 0.472 | printed | Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 192.74 | mm | 0.771 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts the aperture stop in the third lens group, claim 2 between its front and rear
  subgroups, which is the long space behind surface 18. The distance is not printed.
- The text prints the values of the three positions without spaces between them; they were separated
  by hand, and all focal lengths follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
