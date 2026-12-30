# Zoom lens, 15 elements, 7.76 to 72.4 mm, f/1.4 to 1.5

- lens: US5223979A/example-3
- source: US5223979A
- example: Example 3 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.76 to 72.4
- f_number: 1.4 to 1.5
- half_field_deg: 27.4 to 3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "Zoom lens system". It has 15 elements with
spherical surfaces only. The focal length is 7.76 to 72.4 mm at f/1.4 to 1.5, with a half field of
27.4 to 3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 16. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 7.76 | 1.4 | 27.4 | 1.2 | 36.1 | 1.3 | 6.576055 |
| 2 | 23.7 | not given | not given | 23.1 | 9.5 | 6 | 6.565125 |
| 3 | 72.4 | 1.5 | 3 | 34.3 | 3.7 | 0.7 | 6.455049 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.137 | 1.7 | 1.80518 / 25.4 | element 1 |
| 2 | 41.405 | 10.32 | 1.60311 / 60.7 | element 2 |
| 3 | -661.316 | 0.1 | air |  |
| 4 | 41.605 | 6.58 | 1.713 / 53.8 | element 3 |
| 5 | 141.945 | d5 | air |  |
| 6 | 81.378 | 1.2 | 1.804 / 46.6 | element 4 |
| 7 | 9.936 | 4.95 | air |  |
| 8 | -21.19 | 1.1 | 1.7725 / 49.6 | element 5 |
| 9 | 34.501 | 0.1 | air |  |
| 10 | 23.5 | 3.17 | 1.84666 / 23.9 | element 6 |
| 11 | -71.594 | d11 | air |  |
| 12 | -28.2741 | 1.2 | 1.6968 / 55.5 | element 7 |
| 13 | -284.279 | d13 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.1 | element 8 |
| 15 | infinity | 4.1 | air |  |
| 16 | -235.189 | 3.84 | 1.6968 / 55.5 | element 9 |
| 17 | -26.688 | 0.1 | air |  |
| 18 | 36.983 | 3.41 | 1.6228 / 57.1 | element 10 |
| 19 | -1191.7 | 0.1 | air |  |
| 20 | 20.267 | 5.8 | 1.516331 / 64.1 | element 11 |
| 21 | -51.145 | 1.5 | 1.84666 / 23.9 | element 12 |
| 22 | 73.836 | 16.09 | air |  |
| 23 | 12.523 | 1.2 | 1.84666 / 23.9 | element 13 |
| 24 | 8.831 | 1.19 | air |  |
| 25 | 12.284 | 3.65 | 1.48749 / 70.2 | element 14 |
| 26 | -65.951 | 1 | air |  |
| 27 | infinity | 4.7 | 1.49782 / 66.8 | element 15 |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.76 | mm | 0.031 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 23.7 | mm | 0.0948 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 72.4 | mm | 0.29 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not place it. Surface 16, the front of the fixed rear group, is a guess: with
  it the full field gets through the lens at both ends.
- The table was read by an AI from the text of the patent and traced before it was taken.
