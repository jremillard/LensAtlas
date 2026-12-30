# Camera lens, 7 elements, 100 mm, f/5.6

- lens: US4113357A/example-2
- source: US4113357A
- example: Example 2 in text.md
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

| position | object distance | focal length | F-number | d6 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | infinity | 100 | 5.6 | 16.614 | 2.888 | 40.19624 |
| 2 | 1092.222 | not given | not given | 17.947 | 1.555 | 40.19624 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.557 | 2.25 | 1.50032 / 81.9 | element 1 |
| 2 | -67.507 | 0.05 | air |  |
| 3 | 27.078 | 2.417 | 1.50032 / 81.9 | element 2 |
| 4 | -85.4 | 0.417 | air |  |
| 5 | -64.585 | 0.667 | 1.7495 / 35 | element 3 |
| 6 | 65.816 | d6 | air |  |
| 7 | -31.899 | 1.083 | 1.69895 / 30 | element 4 |
| 8 | -10.884 | 0.333 | 1.60311 / 60.7 | element 5 |
| 9 | 56.259 | 0.667 | air |  |
| 10 | -182.572 | 0.5 | 1.6968 / 55.6 | element 6 |
| 11 | 18.67 | d11 | air |  |
| 12 | -49.985 | 0.833 | 1.50032 / 81.9 | element 7 |
| 13 | -14.37 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | position 1 | 100 | mm | 0.4 | printed | Example 2 in text.md |
| f_a | focal length of the first group | surfaces 1 to 6 | 37.5 | mm | 0.15 | printed | text.md, table |
| f_b | focal length of the diverging group | surfaces 7 to 11 | -15 | mm | 0.06 | printed | text.md, table |
| f_c | focal length of the third group | surfaces 12 to 13 | 40.222 | mm | 0.15 | printed | text.md, table |
| image_2 | image distance from the last surface | position 2 | 40.19624 | mm | 0.1 | printed | text.md, Example 2: the printed distance of 1161.14 mm from the film to the object |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Position 2: the diverging group is moved about 1.333 mm backward for a magnification of about 1/10
  (0.0949 in the trace). The film is 1161.14 mm away from the object, as printed. The spaces come
  from the movement; the patent prints none for this position.
- Focusing moves the diverging group (surfaces 7 to 11) backward.
- The table was read by an AI from the text of the patent and traced before it was taken.
