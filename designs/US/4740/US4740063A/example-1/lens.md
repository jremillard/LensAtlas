# Zoom lens, 11 elements, 82.3 to 195 mm, f/4.6

- lens: US4740063A/example-1
- source: US4740063A
- example: Example 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 82.3 to 195
- f_number: 4.6
- half_field_deg: 15.2 to 6.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto zoom lens system". It
has 11 elements with spherical surfaces only. The focal length is 82.3 to 195 mm at f/4.6, with a
half field of 15.2 to 6.2 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 82.3 | 4.6 | 15.2 | 4.61 | 30.9 | 12.77 | 57.458935 |
| 2 | 195 | 4.6 | 6.2 | 39 | 1.59 | 7.7 | 57.33647 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.95 | 5.79 | 1.51633 / 64.1 | element 1 |
| 2 | 355.189 | 0.1 | air |  |
| 3 | 80.578 | 2.3 | 1.80518 / 25.4 | element 2 |
| 4 | 49.7 | 1.35 | air |  |
| 5 | 53 | 7.19 | 1.51633 / 64.1 | element 3 |
| 6 | 1942.416 | d6 | air |  |
| 7 | -101.2 | 1.7 | 1.60311 / 60.7 | element 4 |
| 8 | 44.7 | 3.58 | air |  |
| 9 | -75.438 | 1.5 | 1.60311 / 60.7 | element 5 |
| 10 | 34.82 | 3.8 | 1.80518 / 25.4 | element 6 |
| 11 | 140.793 | d11 | air |  |
| 12 | 81.685 | 6.71 | 1.48749 / 70.1 | element 7 |
| 13 | -28.98 | 1.6 | 1.80518 / 25.4 | element 8 |
| 14 | -46.5 | d14 | air |  |
| 15 | 32.725 | 5.64 | 1.48749 / 70.1 | element 9 |
| 16 | 65.243 | 29.41 | air |  |
| 17 | 88.2 | 3.19 | 1.5231 / 50.8 | element 10 |
| 18 | 727.416 | 9.24 | air |  |
| 19 | -23.5 | 1.9 | 1.54072 / 47.2 | element 11 |
| 20 | -38.823 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82.3 | mm | 0.329 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 57.4 | mm | 0.23 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 195 | mm | 0.78 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 57.4 | mm | 0.23 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
