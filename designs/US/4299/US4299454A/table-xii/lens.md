# Zoom lens, 14 elements, 25.5 to 105 mm, f/3.7

- lens: US4299454A/table-xii
- source: US4299454A
- example: TABLE XII in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25.5 to 105
- f_number: 3.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Wide angle to long focus zoom lens". It has 14
elements with spherical surfaces only. The focal length is 25.5 to 105 mm at f/3.7. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 13. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d12 | d24 |
|---|---|---|---|---|---|
| 1 | 25.5 | 3.7 | 0.1 | 31.93 | 39.35074 |
| 2 | 40 | 3.7 | 6.64 | 16.07 | 52.85303 |
| 3 | 105 | 3.7 | 45.2 | 0.39 | 68.52725 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 343.179 | 4 | 1.805 / 25.5 | element 1 |
| 2 | 87.924 | 9.5 | 1.691 / 57.7 | element 2 |
| 3 | -412.177 | 0.15 | air |  |
| 4 | 72.251 | 4.5 | 1.804 / 46.5 | element 3 |
| 5 | 145.982 | d5 | air |  |
| 6 | 68.558 | 2 | 1.834 / 37.3 | element 4 |
| 7 | 19.481 | 8 | air |  |
| 8 | -91.032 | 2 | 1.834 / 37.3 | element 5 |
| 9 | 41.216 | 4.69 | air |  |
| 10 | 40.739 | 7.7 | 1.762 / 26.6 | element 6 |
| 11 | -19.592 | 2 | 1.834 / 37.3 | element 7 |
| 12 | -689.714 | d12 | air |  |
| 13 | 35.503 | 1.5 | 1.805 / 25.5 | element 8 |
| 14 | 22.13 | 6.5 | 1.713 / 53.9 | element 9 |
| 15 | -538.122 | 0.15 | air |  |
| 16 | 41.92 | 4 | 1.713 / 53.9 | element 10 |
| 17 | 526.965 | 2.7 | air |  |
| 18 | -37.06 | 1.5 | 1.57 / 42.6 | element 11 |
| 19 | 47.131 | 5.29 | air |  |
| 20 | -103.372 | 4 | 1.623 / 60.1 | element 12 |
| 21 | -26.839 | 6.33 | air |  |
| 22 | 60.673 | 10 | 1.488 / 70.4 | element 13 |
| 23 | -18.358 | 1.8 | 1.834 / 37.3 | element 14 |
| 24 | -73.946 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.5 | mm | 0.43 | printed | TABLE XII in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.68 | printed | TABLE XII in text.md |
| f_3 | focal length | position 3 | 105 | mm | 1.79 | printed | TABLE XII in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table also has a position at 85 mm. Its spaces (28.06 and 2.66) give 79.9 mm, so one of them
  is a misprint. That position is left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
