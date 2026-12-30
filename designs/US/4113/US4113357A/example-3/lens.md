# Camera lens, 9 elements, 100 mm, f/8

- lens: US4113357A/example-3
- source: US4113357A
- example: Example 3 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 100
- f_number: 8
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nippon Kogaku K. K. from the patent "Telephoto lens system". It has 9 elements with
spherical surfaces only. The focal length is 100 mm at f/8.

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

| position | object distance | focal length | F-number | d5 | d10 | d16 |
|---|---|---|---|---|---|---|
| 1 | infinity | 100 | 8 | 22.208 | 4.483 | 13.50876 |
| 2 | 749.7495 | not given | not given | 24.541 | 2.15 | 13.50876 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.142 | 1.167 | 1.5168 / 64.2 | element 1 |
| 2 | -61.667 | 0.033 | air |  |
| 3 | 29.157 | 1.367 | 1.50032 / 81.9 | element 2 |
| 4 | -58.842 | 1.167 | 1.7495 / 35 | element 3 |
| 5 | 83.74 | d5 | air |  |
| 6 | infinity | 0.8 | 1.69895 / 30 | element 4 |
| 7 | -14.985 | 0.25 | 1.5168 / 64.2 | element 5 |
| 8 | 15.833 | 1.333 | air |  |
| 9 | -18.333 | 0.333 | 1.61266 / 44.3 | element 6 |
| 10 | 39.917 | d10 | air |  |
| 11 | 14.333 | 2.767 | 1.50032 / 81.9 | element 7 |
| 12 | 79.515 | 18.6 | air |  |
| 13 | -6.995 | 0.8 | 1.76684 / 46.6 | element 8 |
| 14 | -11.79 | 0.067 | air |  |
| 15 | infinity | 1.7667 | 1.51454 / 54.6 | element 9 |
| 16 | -11.798 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | position 1 | 100 | mm | 0.4 | printed | Example 3 in text.md |
| f_a | focal length of the first group | surfaces 1 to 5 | 40.667 | mm | 0.15 | printed | text.md, table |
| f_b | focal length of the diverging group | surfaces 6 to 10 | -14.167 | mm | 0.06 | printed | text.md, table |
| f_c | focal length of the third group | surfaces 11 to 16 | 34.833 | mm | 0.15 | printed | text.md, table |
| image_2 | image distance from the last surface | position 2 | 13.50876 | mm | 0.1 | printed | text.md, Example 3: the printed distance of 820.4 mm from the film to the object |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent also focuses this lens by moving the first group forward by about 2.333 mm, for a
  magnification of about 1/7.
- Position 2: the diverging group is moved about 2.333 mm backward for a magnification of about 1/7
  (0.1411 in the trace). The film is 820.4 mm away from the object, as printed.
- Focusing moves the diverging group (surfaces 6 to 10) backward.
- The table was read by an AI from the text of the patent and traced before it was taken.
