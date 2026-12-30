# Zoom lens, 13 elements, 71.97 to 202.54 mm, f/4.12 to 5.78

- lens: US4729643A/example-3
- source: US4729643A
- example: Example 3 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.97 to 202.54
- f_number: 4.12 to 5.78
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Tokina Optical Co., Ltd. from the patent "Telephoto zoom lens system for camera". It
has 13 elements with spherical surfaces only. The focal length is 71.97 to 202.54 mm at f/4.12 to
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

| position | focal length | F-number | d3 | d10 | d22 |
|---|---|---|---|---|---|
| 1 | 71.97 | 4.12 | 3.267 | 22.259 | 43.457 |
| 2 | 118.21 | not given | 24.111 | 12.756 | 46.289 |
| 3 | 202.54 | 5.78 | 31.609 | 1.399 | 64.317 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.017 | 1.4 | 1.80518 / 25.4 | element 1 |
| 2 | 34.546 | 7 | 1.5168 / 64.2 | element 2 |
| 3 | -439.705 | d3 | air |  |
| 4 | -95.125 | 1 | 1.6935 / 53.2 | element 3 |
| 5 | 58.63 | 1.6 | air |  |
| 6 | -161.645 | 1 | 1.6935 / 53.2 | element 4 |
| 7 | 32.668 | 3.6 | 1.78472 / 25.7 | element 5 |
| 8 | -240.205 | 1.1 | air |  |
| 9 | -51.674 | 1 | 1.6935 / 53.2 | element 6 |
| 10 | 505.18 | d10 | air |  |
| 11 | 1289.983 | 2.9 | 1.48749 / 70.1 | element 7 |
| 12 | -47.947 | 0.11 | air |  |
| 13 | 41.295 | 5.7 | 1.5168 / 64.2 | element 8 |
| 14 | -39.96 | 1 | 1.80518 / 25.4 | element 9 |
| 15 | 345.901 | 0.25 | air |  |
| 16 | 34.254 | 3.56 | 1.5168 / 64.2 | element 10 |
| 17 | 704.282 | 17.9 | air |  |
| 18 | 64.837 | 1 | 1.744 / 44.7 | element 11 |
| 19 | 19.19 | 4.25 | 1.5927 / 35.3 | element 12 |
| 20 | -64.982 | 9 | air |  |
| 21 | -21.305 | 1 | 1.6968 / 55.5 | element 13 |
| 22 | -228.613 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.97 | mm | 0.288 | printed | Example 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 43.457 | mm | 0.43182 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 118.21 | mm | 0.473 | printed | Example 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 46.289 | mm | 0.70926 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 202.54 | mm | 0.81 | printed | Example 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 64.317 | mm | 1.21524 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image distance of the middle position is not printed; it is calculated.
- The stop is not in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
