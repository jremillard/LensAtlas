# Zoom lens, 18 elements, 35.13 to 104.93 mm, f/3.5 to 4.5

- lens: US4501475A/embodiment-3
- source: US4501475A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.13 to 104.93
- f_number: 3.5 to 4.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konishiroku Photo Industry Co., Ltd. from the patent "Zoom lens". It has 18 elements
with spherical surfaces only. The focal length is 35.13 to 104.93 mm at f/3.5 to 4.5. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d12 | d22 | d28 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 35.13 | 3.5 | 2 | 31 | 9.72 | 0.2 | 34.98519 |
| 2 | 61.73 | 4 | 16.5 | 16.5 | 5 | 19.42 | 34.98206 |
| 3 | 104.93 | 4.5 | 30 | 3 | 5.86 | 32.06 | 34.97842 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1685.046 | 2 | 1.80518 / 25 | element 1 |
| 2 | 137.358 | 5 | 1.6223 / 53.2 | element 2 |
| 3 | -546.643 | 0.2 | air |  |
| 4 | 56.914 | 5 | 1.6968 / 55.5 | element 3 |
| 5 | 391.533 | d5 | air |  |
| 6 | 335.982 | 1.2 | 1.816 / 46.6 | element 4 |
| 7 | 19.658 | 6.55 | air |  |
| 8 | -65.425 | 2.3 | 1.80518 / 25.4 | element 5 |
| 9 | -42.732 | 1.2 | 1.816 / 46.6 | element 6 |
| 10 | -355.394 | 0.2 | air |  |
| 11 | 35.932 | 2.5 | 1.80518 / 25.4 | element 7 |
| 12 | 91.601 | d12 | air |  |
| 13 | 41.828 | 4.5 | 1.62299 / 58.2 | element 8 |
| 14 | -21.388 | 1 | 1.80518 / 25.4 | element 9 |
| 15 | -48.271 | 0.2 | air |  |
| 16 | 29.922 | 3 | 1.6968 / 55.5 | element 10 |
| 17 | -109.384 | 2.43 | air |  |
| 18 | 1809.543 | 2.5 | 1.80518 / 25.4 | element 11 |
| 19 | -29.369 | 1.2 | 1.816 / 46.6 | element 12 |
| 20 | 66.894 | 2.6 | air |  |
| 21 | -32.694 | 1 | 1.7859 / 44.2 | element 13 |
| 22 | 39.471 | d22 | air |  |
| 23 | -60.366 | 3 | 1.713 / 53.8 | element 14 |
| 24 | -25.579 | 1 | 1.80518 / 25.4 | element 15 |
| 25 | -28.919 | 0.2 | air |  |
| 26 | 754.056 | 1 | 1.834 / 37.2 | element 16 |
| 27 | 23.608 | 6.5 | 1.51633 / 64.1 | element 17 |
| 28 | -53.665 | d28 | air |  |
| 29 | 41.426 | 7 | 1.51633 / 64.1 | element 18 |
| 30 | 221.545 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.13 | mm | 0.141 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 61.73 | mm | 0.247 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 104.93 | mm | 0.42 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the space dII of the middle position is printed as 150. Used here: 16.50. With
  it the focal length and the image place agree with the other positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
