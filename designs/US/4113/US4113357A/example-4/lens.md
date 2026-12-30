# Camera lens, 9 elements, 100 mm, f/8

- lens: US4113357A/example-4
- source: US4113357A
- example: Example 4 in text.md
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

| position | object distance | focal length | F-number | d6 | d11 | d16 |
|---|---|---|---|---|---|---|
| 1 | infinity | 100 | 8 | 12.192 | 1.472 | 11.72571 |
| 2 | 931.9653 | not given | not given | 13.067 | 0.597 | 11.72571 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.409 | 1.813 | 1.50032 / 81.9 | element 1 |
| 2 | -52.905 | 0.038 | air |  |
| 3 | 21.406 | 1.763 | 1.50032 / 81.9 | element 2 |
| 4 | -59.375 | 0.388 | air |  |
| 5 | -45 | 0.625 | 1.7495 / 35 | element 3 |
| 6 | 55.968 | d6 | air |  |
| 7 | -21.434 | 0.813 | 1.69895 / 30 | element 4 |
| 8 | -8.861 | 0.288 | 1.5168 / 64.2 | element 5 |
| 9 | 60.284 | 0.5 | air |  |
| 10 | -48.75 | 0.375 | 1.6968 / 55.6 | element 6 |
| 11 | 13.432 | d11 | air |  |
| 12 | -20.75 | 0.5 | 1.51454 / 54.6 | element 7 |
| 13 | -10.399 | 28.067 | air |  |
| 14 | -19.068 | 0.5 | 1.5168 / 64.2 | element 8 |
| 15 | -28.75 | 0.375 | 1.51118 / 50.9 | element 9 |
| 16 | -18.584 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | position 1 | 100 | mm | 0.4 | printed | Example 4 in text.md |
| f_a | focal length of the first group | surfaces 1 to 6 | 28.125 | mm | 0.15 | printed | text.md, table |
| f_b | focal length of the diverging group | surfaces 7 to 11 | -11.25 | mm | 0.06 | printed | text.md, table |
| f_c | focal length of the third group | surfaces 12 to 16 | 40 | mm | 0.15 | printed | text.md, table |
| image_2 | image distance from the last surface | position 2 | 11.72571 | mm | 0.1 | printed | text.md, Example 4: the printed distance of 993.4 mm from the film to the object |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Position 2: the diverging group is moved about 0.875 mm backward for a magnification of about 1/10
  (0.1107 in the trace). The film is 993.4 mm away from the object, as printed.
- Focusing moves the diverging group (surfaces 7 to 11) backward.
- The table was read by an AI from the text of the patent and traced before it was taken.
