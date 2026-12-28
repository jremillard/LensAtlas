# Camera lens, 8 elements, 20.6 mm, f/3.3

- lens: US7324293B2/table-3
- source: US7324293B2
- example: Table 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.6
- f_number: 3.3
- half_field_deg: 35.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PENTAX Corporation from the patent "Wide-angle lens system". It has 8 elements with
spherical surfaces only. The focal length is 20.6 mm at f/3.3, with a half field of 35.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.999 | 2.43 | 1.66672 / 48.3 | element 1 |
| 2 | 83.36 | 0.1 | air |  |
| 3 | 17.736 | 1.2 | 1.7725 / 49.6 | element 2 |
| 4 | 8.21 | 3.3 | air |  |
| 5 | 32.129 | 1.2 | 1.7725 / 49.6 | element 3 |
| 6 | 9.492 | 4.2 | air |  |
| 7 | 20.295 | 4.3 | 1.76182 / 26.5 | element 4 |
| 8 | -70.229 | 1.55 | air |  |
| 9 | infinity | 1 | air | stop in the patent, stop |
| 10 | 113.064 | 5.07 | 1.58313 / 59.4 | 9 in the patent, element 5 |
| 11 | -23.796 | 2 | 1.80518 / 25.4 | 10 in the patent, element 6 |
| 12 | 28.503 | 0.81 | air | 11 in the patent |
| 13 | 460.778 | 2.72 | 1.48749 / 70.2 | 12 in the patent, element 7 |
| 14 | -12.264 | 0.1 | air | 13 in the patent |
| 15 | -84.271 | 1.98 | 1.6968 / 55.5 | 14 in the patent, element 8 |
| 16 | -20.25 | 37.815847 | air | 15 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.6 | mm | 0.0824 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 37.8 | mm | 0.151 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  number of surfaces.
