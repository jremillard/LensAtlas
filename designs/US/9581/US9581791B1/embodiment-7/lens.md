# Wide-angle lens, 6 elements, 4.156 mm, f/2.8

- lens: US9581791B1/embodiment-7
- source: US9581791B1
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.156
- f_number: 2.8
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO.LTD. from the patent "Optical image
capturing system". It has 6 elements with spherical surfaces only. The focal length is 4.156 mm at
f/2.8, with a half field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.49320912 | 2 | 1.835 / 42.7 | element 1 |
| 2 | 4.69436922 | 6.547 | air |  |
| 3 | 7.72680755 | 0.5 | 1.555 / 58.91 | element 2 |
| 4 | 4.108930752 | 0.494 | air |  |
| 5 | 7.229317316 | 4 | 1.847 / 23.8 | element 3 |
| 6 | 7.366242642 | 0.374 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | 6.914164968 | 3.713 | 1.835 / 42.7 | element 4 |
| 9 | -7.151532421 | 0.36 | air |  |
| 10 | 16.30982058 | 2.488 | 1.609 / 53.53 | element 5 |
| 11 | -3.202837951 | 3.784 | 1.847 / 23.8 | element 6 |
| 12 | -101.2926313 | 0.129 | air |  |
| 13 | infinity | 1.5 | 1.517 / 64.13 |  |
| 14 | infinity | 4.01 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.156 | mm | 0.0166 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.366 | mm | 0.0509 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -16.593 | mm | 0.133 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 31.536 | mm | 0.252 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.605 | mm | 0.0368 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.945 | mm | 0.0316 | printed | TABLE-US-00018 or the text next to it |
| ih | image height of the chief ray, magnitude | 60.0 deg | 4 | mm | 0.08 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, focal lengths of the elements.
- **Doubtful value** `f_element3` (calculated 31.8947): element focal length computed at the 555 nm
  reference wavelength while the listed index/Abbe are d-line values; the 1.847/23.8 element differs
  by about 1%.
