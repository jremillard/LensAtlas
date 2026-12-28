# Camera lens, 7 elements, 7.91 mm, f/1.65

- lens: US9753249B2/table-30
- source: US9753249B2
- example: Table 30, TABLE-US-00030 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.91
- f_number: 1.65
- half_field_deg: 21.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image capturing
unit and electronic device". It has 7 elements with spherical surfaces only. The focal length is
7.91 mm at f/1.65, with a half field of 21.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.008 | 0.75 | 1.606 / 43.7 | element 1 |
| 2 | 4.609 | 1.085 | air |  |
| 3 | 24.811 | 1.33 | 1.804 / 46.6 | element 2 |
| 4 | -26.226 | 0.7 | air |  |
| 5 | infinity | -0.605 | air | stop |
| 6 | 6.227 | 3.42 | 1.804 / 46.6 | element 3 |
| 7 | 5.909 | 1.045 | air |  |
| 8 | -13.187 | 2.55 | 1.741 / 52.6 | element 4 |
| 9 | -5.426 | 0.1 | air |  |
| 10 | 11.388 | 3.58 | 1.804 / 46.6 | element 5 |
| 11 | -5.501 | 0.01 | 1.514 / 38.8 | element 6 |
| 12 | -5.499 | 3.8 | 1.847 / 23.8 | element 7 |
| 13 | 17.246 | 1 | air |  |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.3 | air |  |
| 16 | infinity | 0.4 | 1.517 / 64.2 |  |
| 17 | infinity | 1.22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.91 | mm | 0.0316 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -10.45 | mm | 0.0836 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 16.04 | mm | 0.128 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 37.95 | mm | 0.304 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 10.92 | mm | 0.0874 | printed | TABLE-US-00030 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.1 | mm | 0.051 | printed | TABLE-US-00030 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -4.57 | mm | 0.0366 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
