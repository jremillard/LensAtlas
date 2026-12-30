# Zoom lens, 12 elements, 71.97 to 202.54 mm, f/4.12 to 5.78

- lens: US4729643A/example-1
- source: US4729643A
- example: Example 1 in text.md
- type: zoom lens
- elements: 12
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
has 12 elements with spherical surfaces only. The focal length is 71.97 to 202.54 mm at f/4.12 to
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
| 1 | 71.97 | 4.12 | 2.247 | 22.2 | 44.944 |
| 2 | 116.9 | not given | 21.734 | 12.96 | 48.785 |
| 3 | 202.54 | 5.78 | 30.421 | 1.277 | 65.867 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.907 | 1.4 | 1.80518 / 25.4 | element 1 |
| 2 | 34.577 | 7.21 | 1.5168 / 64.2 | element 2 |
| 3 | -261.273 | d3 | air |  |
| 4 | -73.159 | 1 | 1.6968 / 55.5 | element 3 |
| 5 | 20.85 | 3.61 | 1.80518 / 25.4 | element 4 |
| 6 | 51.473 | 2.45 | air |  |
| 7 | -57.152 | 1 | 1.60311 / 60.7 | element 5 |
| 8 | 300.927 | d8 | air |  |
| 9 | -2021.958 | 2.73 | 1.48749 / 70.1 | element 6 |
| 10 | -52.159 | 0.11 | air |  |
| 11 | 32.396 | 6.37 | 1.5168 / 64.2 | element 7 |
| 12 | -42.248 | 1 | 1.80518 / 25.4 | element 8 |
| 13 | 295.543 | 0.25 | air |  |
| 14 | 37.316 | 3.56 | 1.5168 / 64.2 | element 9 |
| 15 | 9135.126 | 17.9 | air |  |
| 16 | 59.483 | 1 | 1.744 / 44.7 | element 10 |
| 17 | 19.513 | 4.25 | 1.5927 / 35.3 | element 11 |
| 18 | -60.312 | 5.8 | air |  |
| 19 | -20.16 | 1 | 1.6968 / 55.5 | element 12 |
| 20 | -274.291 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.97 | mm | 0.288 | printed | Example 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 44.944 | mm | 0.43182 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 116.9 | mm | 0.468 | printed | Example 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 48.785 | mm | 0.7014 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 202.54 | mm | 0.81 | printed | Example 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 65.867 | mm | 1.21524 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image distance of the middle position is not printed; it is calculated.
- The stop is not in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
