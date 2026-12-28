# Camera lens, 10 elements, 84 mm, f/1.44

- lens: US12326542B2/embodiment-1
- source: US12326542B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 84
- f_number: 1.44
- half_field_deg: 14.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by SAMYANG OPTICS CO., LTD from the patent "Lens optical system". It has 10 elements
with spherical surfaces only. The focal length is 84 mm at f/1.44, with a half field of 14.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.666 | 8.676 | 1.94595 / 17.98 | element 1 |
| 2 | 194.255 | 5 | air |  |
| 3 | 34.856 | 10.554 | 1.60311 / 60.69 | element 2 |
| 4 | 17746.93 | 1.7 | 1.94595 / 17.98 | element 3 |
| 5 | 25.829 | 4.615 | air |  |
| 6 | 32.439 | 5.868 | 1.8042 / 46.5 | element 4 |
| 7 | 141.515 | 1.45428 | air |  |
| 8 | 393.149 | 1.7 | 1.72825 / 28.32 | element 5 |
| 9 | 26.869 | 9.25601 | air |  |
| 10 | infinity | 1.455 | air | stop |
| 11 | 85.562 | 5 | 1.84666 / 23.78 | element 6 |
| 12 | 19.536 | 6.016 | 1.83481 / 42.72 | element 7 |
| 13 | 146.613 | 8.02 | air |  |
| 14 | 115.367 | 5 | 1.5168 / 64.2 | element 8 |
| 15 | 54.896 | 7.16 | 1.92286 / 20.88 | element 9 |
| 16 | -48.639 | 5.07 | air |  |
| 17 | -44.573 | 1.7 | 1.7725 / 49.62 | element 10 |
| 18 | 651.176 | 15.709 | air |  |
| 19 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 20 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 84 | mm | 0.336 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
