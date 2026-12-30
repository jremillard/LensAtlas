# Zoom lens, 12 elements, 72.099 to 203.691 mm, f/4.12 to 5.78

- lens: US4729643A/example-4
- source: US4729643A
- example: Example 4 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.099 to 203.691
- f_number: 4.12 to 5.78
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Tokina Optical Co., Ltd. from the patent "Telephoto zoom lens system for camera". It
has 12 elements with spherical surfaces only. The focal length is 72.099 to 203.691 mm at f/4.12 to
5.78. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d3 | d8 | d20 |
|---|---|---|---|---|---|
| 1 | 72.099 | 4.12 | 3.087 | 23.131 | 41.175 |
| 2 | 117.087 | not given | 22.908 | 13.936 | 44.868 |
| 3 | 203.691 | 5.78 | 31.729 | 2.105 | 62.197 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.952 | 1.4 | 1.80518 / 25.4 | element 1 |
| 2 | 35.226 | 6.6 | 1.5168 / 64.2 | element 2 |
| 3 | -250.496 | d3 | air |  |
| 4 | -71.5 | 1 | 1.6968 / 55.5 | element 3 |
| 5 | 21.112 | 3.5 | 1.80518 / 25.4 | element 4 |
| 6 | 55.05 | 2.6 | air |  |
| 7 | -54.597 | 1 | 1.60311 / 60.7 | element 5 |
| 8 | 276.201 | d8 | air |  |
| 9 | 105.24 | 4.1 | 1.48749 / 70.1 | element 6 |
| 10 | -41.573 | 0.3 | air |  |
| 11 | 33.408 | 3.2 | 1.48749 / 70.1 | element 7 |
| 12 | 217.507 | 0.3 | air |  |
| 13 | 71.381 | 4.1 | 1.48749 / 70.1 | element 8 |
| 14 | -42.445 | 1 | 1.80518 / 25.4 | element 9 |
| 15 | 417.237 | 25 | air |  |
| 16 | 145.651 | 1 | 1.744 / 44.7 | element 10 |
| 17 | 24.411 | 4 | 1.5927 / 35.3 | element 11 |
| 18 | -33.86 | 5.8 | air |  |
| 19 | -22.841 | 1 | 1.6968 / 55.5 | element 12 |
| 20 | -837.832 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.099 | mm | 0.288 | printed | Example 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 41.175 | mm | 0.432594 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 117.087 | mm | 0.468 | printed | Example 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 44.868 | mm | 0.702522 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 203.691 | mm | 0.815 | printed | Example 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 62.197 | mm | 1.222146 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image distance of the middle position is not printed; it is calculated.
- The stop is not in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
