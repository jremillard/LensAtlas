# Zoom lens, 6 elements, 70 to 145 mm, f/2.8 to 4

- lens: US4304466A/table-i
- source: US4304466A
- example: TABLE I in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 70 to 145
- f_number: 2.8 to 4
- half_field_deg: 16.0 to 7.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Zoom lens". It has 6 elements with spherical
surfaces only. The focal length is 70 to 145 mm at f/2.8 to 4. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 4.155 behind surface 10, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 |
|---|---|---|---|---|---|
| 1 | 70 | 2.8 | 16.0 | 75.92 | 61.46739 |
| 2 | 92 | 3.2 | not given | 41.09 | 71.49791 |
| 3 | 145 | 4 | 7.9 | 0.5 | 95.59264 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -96.483 | 3.8 | 1.815 / 43.2 | element 1 |
| 2 | 93.362 | 1.13 | air |  |
| 3 | 94.885 | 7.96 | 1.674 / 31.9 | element 2 |
| 4 | -225.454 | d4 | air |  |
| 5 | 48.984 | 6.08 | 1.7 / 54.7 | element 3 |
| 6 | -350.307 | 0.3 | air |  |
| 7 | 36.342 | 5.31 | 1.675 / 48.4 | element 4 |
| 8 | 277.063 | 0.76 | air |  |
| 9 | -1107.411 | 12.47 | 1.754 / 27.6 | element 5 |
| 10 | 22.283 | 8.31 | air |  |
| 11 | 49.921 | 6.82 | 1.802 / 25.6 | element 6 |
| 12 | 75.151 | d12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 70 | mm | 0.84 | printed | TABLE I in text.md |
| f_2 | focal length | position 2 | 92 | mm | 1.1 | printed | TABLE I in text.md |
| f_3 | focal length | position 3 | 145 | mm | 1.74 | printed | TABLE I in text.md |
| f_front | focal length of the first group |  | -148.7 | mm | 0.5 | printed | TABLE VII in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The print shows a lone 2 at the place of the variable space.
- The text only says that the diaphragm lies between the last two elements and moves with them.
- The table was read by an AI from the text of the patent and traced before it was taken.
