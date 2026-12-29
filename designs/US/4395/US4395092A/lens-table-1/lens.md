# Zoom lens, 12 elements, 82 to 195 mm, f/4.5

- lens: US4395092A/lens-table-1
- source: US4395092A
- example: Lens table 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82 to 195
- f_number: 4.5
- half_field_deg: 15.2 to 6.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Compact telephoto zoom lens". It
has 12 elements with spherical surfaces only. The focal length is 82 to 195 mm at f/4.5, with a half
field of 15.2 to 6.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 82 | 4.5 | 15.2 | 4.409 | 30.98 | 11.897 | 55.391886 |
| 2 | 135 | 4.5 | not given | 26.751 | 17.429 | 3.105 | 55.39158 |
| 3 | 195 | 4.5 | 6.2 | 37.624 | 1.718 | 7.943 | 55.390776 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.373 | 3.95 | 1.51633 / 64.1 | element 1 |
| 2 | 284.393 | 0.1 | air |  |
| 3 | 69.12 | 2.3 | 1.80518 / 25.4 | element 2 |
| 4 | 46.684 | 8.05 | 1.48749 / 70.1 | element 3 |
| 5 | -1885.831 | d5 | air |  |
| 6 | -161.88 | 1.7 | 1.6968 / 55.5 | element 4 |
| 7 | 46.01 | 4.45 | air |  |
| 8 | -60 | 1.5 | 1.6968 / 55.5 | element 5 |
| 9 | 40.111 | 3.8 | 1.80518 / 25.4 | element 6 |
| 10 | -1590 | d10 | air |  |
| 11 | 114.3 | 5 | 1.58913 / 61 | element 7 |
| 12 | -42.52 | 1.6 | 1.80518 / 25.4 | element 8 |
| 13 | -83 | d13 | air |  |
| 14 | 39.214 | 4.1 | 1.58913 / 61 | element 9 |
| 15 | -2275 | 1.79 | air |  |
| 16 | -269.221 | 2.1 | 1.80518 / 25.4 | element 10 |
| 17 | 269.221 | 32.87 | air |  |
| 18 | 71.7 | 3.5 | 1.62588 / 35.7 | element 11 |
| 19 | -265 | 8.45 | air |  |
| 20 | -30.398 | 1.7 | 1.8061 / 40.9 | element 12 |
| 21 | -79.717 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82 | mm | 0.5 | printed | lens table of Lens table 1 in text.md |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | lens table of Lens table 1 in text.md |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
