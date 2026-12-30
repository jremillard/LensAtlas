# Zoom lens, 15 elements, 36.1 to 102 mm, f/3.6

- lens: US4576443A/example-6
- source: US4576443A
- example: Example 6 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.1 to 102
- f_number: 3.6
- half_field_deg: 32.4 to 11.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens with high variable
power ratio including wide-angle capability". It has 15 elements with spherical surfaces only. The
focal length is 36.1 to 102 mm at f/3.6, with a half field of 32.4 to 11.7 degrees. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | half field (deg) | d5 | d13 | d15 | d28 |
|---|---|---|---|---|---|---|
| 1 | 36.1 | 32.4 | 1.15 | 16.97 | 11.72 | 37.85 |
| 2 | 69.941 | not given | 18.94 | 6.75 | 4.15 | 45.4707 |
| 3 | 102 | 11.7 | 27.41 | 0.38 | 2.04 | 47.52 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111.76 | 2.5 | 1.80518 / 25.4 | element 1 |
| 2 | 48.983 | 8.7 | 1.6968 / 55.5 | element 2 |
| 3 | 294.907 | 0.1 | air |  |
| 4 | 57.789 | 5.9 | 1.757 / 47.9 | element 3 |
| 5 | 260 | d5 | air |  |
| 6 | 560.804 | 1.7 | 1.83481 / 42.7 | element 4 |
| 7 | 26.766 | 2 | air |  |
| 8 | 43 | 1.5 | 1.7725 / 49.6 | element 5 |
| 9 | 20.455 | 4.8 | air |  |
| 10 | -42.52 | 1.3 | 1.72916 / 54.7 | element 6 |
| 11 | 70.68 | 0.26 | air |  |
| 12 | 39.396 | 3.6 | 1.80518 / 25.4 | element 7 |
| 13 | -112.693 | d13 | air |  |
| 14 | 54.532 | 2.7 | 1.6968 / 55.5 | element 8 |
| 15 | -345.6 | d15 | air |  |
| 16 | 22.834 | 4.3 | 1.8061 / 40.9 | element 9 |
| 17 | 148.331 | 2.2 | air |  |
| 18 | -63.45 | 1.35 | 1.80518 / 25.4 | element 10 |
| 19 | 41.189 | 2.63 | air |  |
| 20 | 39.802 | 1.25 | 1.8061 / 37.2 | element 11 |
| 21 | 19.725 | 5.9 | 1.48749 / 70.1 | element 12 |
| 22 | -54.727 | 5.28 | air |  |
| 23 | -84.612 | 4.3 | 1.6223 / 53.2 | element 13 |
| 24 | -23.667 | 5.17 | air |  |
| 25 | -16.432 | 1.5 | 1.83481 / 42.7 | element 14 |
| 26 | -36.49 | 0.1 | air |  |
| 27 | 128.792 | 3.8 | 1.65844 / 50.9 | element 15 |
| 28 | -86.681 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.1 | mm | 0.144 | printed | Example 6 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 37.85 | mm | 0.2166 | printed | Example 6 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | Example 6 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 47.52 | mm | 0.612 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
