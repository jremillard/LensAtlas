# Camera lens, 7 elements, 100 mm, f/5.6

- lens: US4113357A/example-1
- source: US4113357A
- example: Example 1 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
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

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | focal length | F-number | d5 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | infinity | 100 | 5.6 | 17.518 | 2.777 | 44.70987 |
| 2 | 1088.443 | not given | not given | 19.018 | 1.277 | 44.70987 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.366 | 2.25 | 1.50032 / 81.9 | element 1 |
| 2 | -90.941 | 0.05 | air |  |
| 3 | 31.549 | 2.42 | 1.50032 / 81.9 | element 2 |
| 4 | -56.162 | 0.5 | 1.7495 / 35 | element 3 |
| 5 | 127.82 | d5 | air |  |
| 6 | -44.096 | 1 | 1.69895 / 30 | element 4 |
| 7 | -13.345 | 0.333 | 1.6425 / 58.1 | element 5 |
| 8 | 37.76 | 0.833 | air |  |
| 9 | 357.048 | 0.333 | 1.6968 / 55.6 | element 6 |
| 10 | 24.316 | d10 | air |  |
| 11 | -61.058 | 0.833 | 1.50032 / 81.9 | element 7 |
| 12 | -16.3995 | d12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | position 1 | 100 | mm | 0.4 | printed | Example 1 in text.md |
| f_a | focal length of the first group | surfaces 1 to 5 | 39.6667 | mm | 0.15 | printed | text.md, table |
| f_b | focal length of the diverging group | surfaces 6 to 10 | -17.6667 | mm | 0.06 | printed | text.md, table |
| f_c | focal length of the third group | surfaces 11 to 12 | 44.5378 | mm | 0.15 | printed | text.md, table |
| image_2 | image distance from the last surface | position 2 | 44.70987 | mm | 0.1 | printed | text.md, Example 1: the printed distance of 1162 mm from the film to the object |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Space d5 of position 2 is printed as 10.0177. Used: 19.018, that is 17.518 and the movement of
  1.5; d10 (1.277) is shorter by the same amount, and with 19.018 the light comes together on the
  film.
- Position 2: the diverging group is moved about 1.5 mm backward for a magnification of about 1/10
  (0.0953 in the trace). The film is 1162 mm away from the object, as printed.
- Focusing moves the diverging group (surfaces 6 to 10) backward.
- The table was read by an AI from the text of the patent and traced before it was taken.
