# Zoom lens, 12 elements, 72.1 to 205.91 mm, f/4.12 to 5.78

- lens: US4729643A/example-5
- source: US4729643A
- example: Example 5 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.1 to 205.91
- f_number: 4.12 to 5.78
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Tokina Optical Co., Ltd. from the patent "Telephoto zoom lens system for camera". It
has 12 elements with spherical surfaces only. The focal length is 72.1 to 205.91 mm at f/4.12 to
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
| 1 | 72.1 | 4.12 | 3.085 | 24.056 | 40.293 |
| 2 | 114.03 | not given | 22.263 | 15.436 | 43.48 |
| 3 | 205.91 | 5.78 | 32.749 | 2.385 | 59.789 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.855 | 1.4 | 1.80518 / 25.4 | element 1 |
| 2 | 35.065 | 6.6 | 1.5168 / 64.2 | element 2 |
| 3 | -249.785 | d3 | air |  |
| 4 | -72.8 | 1 | 1.6968 / 55.5 | element 3 |
| 5 | 20.983 | 3.5 | 1.80518 / 25.4 | element 4 |
| 6 | 53.274 | 2.6 | air |  |
| 7 | -57.838 | 1 | 1.60311 / 60.7 | element 5 |
| 8 | 238.46 | d8 | air |  |
| 9 | 230.948 | 4.1 | 1.48749 / 70.1 | element 6 |
| 10 | -36.522 | 0.3 | air |  |
| 11 | 34.907 | 2.8 | 1.48749 / 70.1 | element 7 |
| 12 | 82.936 | 0.3 | air |  |
| 13 | 36.394 | 5 | 1.48749 / 70.1 | element 8 |
| 14 | -47.014 | 1 | 1.80518 / 25.4 | element 9 |
| 15 | 230.855 | 25 | air |  |
| 16 | -198.632 | 1 | 1.744 / 44.7 | element 10 |
| 17 | 23.666 | 4 | 1.5927 / 35.3 | element 11 |
| 18 | -25.587 | 5.8 | air |  |
| 19 | -19.438 | 1 | 1.6968 / 55.5 | element 12 |
| 20 | -88.124 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.1 | mm | 0.288 | printed | Example 5 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 40.293 | mm | 0.4326 | printed | Example 5 in text.md |
| f_2 | focal length | position 2 | 114.03 | mm | 0.456 | printed | Example 5 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 43.48 | mm | 0.68418 | printed | Example 5 in text.md |
| f_3 | focal length | position 3 | 205.91 | mm | 0.824 | printed | Example 5 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 59.789 | mm | 1.23546 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image distance of the middle position is not printed; it is calculated.
- The stop is not in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
