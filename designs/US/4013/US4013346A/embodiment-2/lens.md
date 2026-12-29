# Reproduction lens, 7 elements, 100 mm, f/3.5

- lens: US4013346A/embodiment-2
- source: US4013346A
- example: Embodiment 2, in text.md
- type: reproduction lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 25
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Olympus Optical Co., Ltd. from the patent "Enlarging lens system". It has 7
elements with spherical surfaces only. The focal length is 100 mm at f/3.5, with a half field of 25
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 11.271 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.383 | 7.956 | 1.6425 / 58.4 | element 1 |
| 2 | 395.198 | 0.663 | air |  |
| 3 | 35.957 | 7.956 | 1.6425 / 58.4 | element 2 |
| 4 | 97.094 | 0.663 | air |  |
| 5 | 34.568 | 5.039 | 1.64 / 60.3 | element 3 |
| 6 | 58.613 | 1.459 | air |  |
| 7 | 66.297 | 2.519 | 1.834 / 37.2 | element 4 |
| 8 | 19.044 | 22.542 | air |  |
| 9 | -18.096 | 2.519 | 1.7552 / 27.5 | element 5 |
| 10 | -31.347 | 0.332 | air |  |
| 11 | -47.462 | 6.299 | 1.651 / 56.2 | element 6 |
| 12 | -26.394 | 0.398 | air |  |
| 13 | -66.443 | 7.558 | 1.651 / 56.2 | element 7 |
| 14 | -34.809 | 49.720573 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that it is between the two negative meniscus lenses. The middle of the space
  is taken.
- The numbers are for the design magnification of 4 (enlarging). The object distance is not printed.
  The printed fb is the focal length of a meniscus lens, not the back focus.
