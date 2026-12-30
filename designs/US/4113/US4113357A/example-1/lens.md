# Camera lens, 7 elements, 100 mm, f/5.6

- lens: US4113357A/example-1
- source: US4113357A
- example: Example 1 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 5.6
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nippon Kogaku K. K. from the patent "Telephoto lens system". It has 7 elements with
spherical surfaces only. The focal length is 100 mm at f/5.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.366 | 2.25 | 1.50032 / 81.9 | element 1 |
| 2 | -90.941 | 0.05 | air |  |
| 3 | 31.549 | 2.42 | 1.50032 / 81.9 | element 2 |
| 4 | -56.162 | 0.5 | 1.7495 / 35 | element 3 |
| 5 | 127.82 | 17.518 | air |  |
| 6 | -44.096 | 1 | 1.69895 / 30 | element 4 |
| 7 | -13.345 | 0.333 | 1.6425 / 58.1 | element 5 |
| 8 | 37.76 | 0.833 | air |  |
| 9 | 357.048 | 0.333 | 1.6968 / 55.6 | element 6 |
| 10 | 24.316 | 2.777 | air |  |
| 11 | -61.058 | 0.833 | 1.50032 / 81.9 | element 7 |
| 12 | -16.3995 | 44.70987 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 1 in text.md |
| f_a | focal length of the first group | surfaces 1 to 5 | 39.6667 | mm | 0.15 | printed | text.md, table |
| f_b | focal length of the diverging group | surfaces 6 to 10 | -17.6667 | mm | 0.06 | printed | text.md, table |
| f_c | focal length of the third group | surfaces 11 to 12 | 44.5378 | mm | 0.15 | printed | text.md, table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focusing moves the diverging group (surfaces 6 to 10) backward.
- The table was read by an AI from the text of the patent and traced before it was taken.
