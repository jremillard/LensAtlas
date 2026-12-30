# Zoom lens, 7 elements, 100 to 166.7 mm, f/4 to 5.6

- lens: US4679913A/example-2
- source: US4679913A
- example: Numerical Example 2 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 166.7
- f_number: 4 to 5.6
- half_field_deg: 31 to 19.85
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon for compact cameras, made of a positive front group and a negative rear group.
It is only about a quarter longer than its shortest focal length. It has seven elements. The focal
length is 100 to 166.7 mm at f/4 to f/5.6.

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

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 100 | 4 | 31 | 43.89 | 13.82821 |
| 2 | 130 | not given | not given | 24.62 | 47.60731 |
| 3 | 166.7 | 5.6 | 19.85 | 10.48 | 88.92215 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.07 | 7 | 1.60311 / 60.7 | element 1 |
| 2 | 126.68 | 10.74 | air |  |
| 3 | -56.27 | 2.93 | 1.8061 / 40.9 | element 2 |
| 4 | 28.88 | 10.95 | 1.70154 / 41.2 | element 3 |
| 5 | 74.15 | 0.27 | air |  |
| 6 | 65.88 | 11.99 | 1.60311 / 60.7 | element 4 |
| 7 | -50.44 | 0.42 | air |  |
| 8 | 126.46 | 7.68 | 1.60311 / 60.7 | element 5 |
| 9 | -155.94 | d9 | air |  |
| 10 | -49.26 | 5.17 | 1.717 / 47.9 | element 6 |
| 11 | -44.18 | 23.72 | air |  |
| 12 | -43.41 | 4.44 | 1.60311 / 60.7 | element 7 |
| 13 | -602.45 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | Numerical Example 2 in text.md |
| f_2 | focal length | position 2 | 130 | mm | 0.52 | printed | Numerical Example 2 in text.md |
| f_3 | focal length | position 3 | 166.7 | mm | 0.667 | printed | Numerical Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- F-number and field are printed for the ends of the range only.
- The table was read by an AI from the text of the patent and traced before it was taken.
