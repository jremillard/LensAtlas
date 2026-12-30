# Camera lens, 8 elements, 1 mm, f/2

- lens: US4258980A/table-3
- source: US4258980A
- example: Table 3 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Vivitar Corporation from the patent "Retrofocus lens". It has 8 elements with
spherical surfaces only. The focal length is 1 mm at f/2, with a half field of 36 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.0665 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.552 | 0.144 | 1.517 / 64.2 | element 1 |
| 2 | 8.704 | 0.007 | air |  |
| 3 | 1.233 | 0.07 | 1.667 / 57.7 | element 2 |
| 4 | 0.434 | 0.29 | air |  |
| 5 | 1.782 | 0.056 | 1.487 / 70.4 | element 3 |
| 6 | 0.754 | 0.148 | air |  |
| 7 | 0.828 | 0.193 | 1.757 / 28.6 | element 4 |
| 8 | 3.553 | 0.133 | air |  |
| 9 | 3.592 | 0.193 | 1.643 / 59.8 | element 5 |
| 10 | -0.771 | 0.082 | air |  |
| 11 | -0.616 | 0.054 | 1.805 / 25.5 | element 6 |
| 12 | 1.955 | 0.075 | air |  |
| 13 | -1.32 | 0.133 | 1.659 / 58.4 | element 7 |
| 14 | -0.627 | 0.007 | air |  |
| 15 | 3.027 | 0.148 | 1.697 / 55.5 | element 8 |
| 16 | -1.28 | 1.37 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.0041 | printed | Table 3 in text.md |
| bf | paraxial focus from the last surface |  | 1.37 | mm | 0.009 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that it is between the elements L4 and L5. The middle of the space is taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
