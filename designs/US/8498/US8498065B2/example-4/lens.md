# Camera lens, 8 elements, 51.63 mm, f/1.25

- lens: US8498065B2/example-4
- source: US8498065B2
- example: Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.63
- f_number: 1.25
- half_field_deg: 23.33
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Lens system and optical apparatus". It has 8
elements with spherical surfaces only. The focal length is 51.63 mm at f/1.25, with a half field of
23.33 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.33 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.574 | 5.5 | 1.90366 / 31.31 | element 1 |
| 2 | 206.0906 | 0.2 | air |  |
| 3 | 29.5832 | 6 | 2.0033 / 28.27 | element 2 |
| 4 | 38.8499 | 2 | air |  |
| 5 | 41.1771 | 2 | 1.92286 / 18.9 | element 3 |
| 6 | 19.7787 | 9.5 | air |  |
| 7 | infinity | 9.2 | air | stop |
| 8 | -19.4166 | 2 | 1.805181 / 25.42 | element 4 |
| 9 | 3374.4434 | 7 | 1.804 / 46.57 | element 5 |
| 10 | -36.6779 | 0.2 | air |  |
| 11 | -56.5118 | 4 | 1.882997 / 40.76 | element 6 |
| 12 | -42.4595 | 0.1 | air |  |
| 13 | -143.9382 | 5 | 1.834807 / 42.71 | element 7 |
| 14 | -44.3487 | 0.3 | air |  |
| 15 | 103.1998 | 4 | 1.754999 / 52.32 | element 8 |
| 16 | -161.9377 | 37.937593 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.63 | mm | 0.207 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 37.9374 | mm | 0.152 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.33 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
