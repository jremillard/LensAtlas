# Camera lens, 7 elements, 8.2 mm, f/1.65

- lens: US9753249B2/table-21
- source: US9753249B2
- example: Table 21, TABLE-US-00021 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.2
- f_number: 1.65
- half_field_deg: 21.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image capturing
unit and electronic device". It has 7 elements with spherical surfaces only. The focal length is 8.2
mm at f/1.65, with a half field of 21.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.936 | 0.75 | 1.606 / 43.7 | element 1 |
| 2 | 7.213 | 0.655 | air |  |
| 3 | 17.92 | 1.682 | 1.804 / 46.6 | element 2 |
| 4 | -17.945 | 1.671 | air |  |
| 5 | infinity | -0.5 | air | stop |
| 6 | 8.492 | 5 | 1.804 / 46.6 | element 3 |
| 7 | 8.233 | 0.975 | air |  |
| 8 | -18.974 | 1.887 | 1.741 / 52.6 | element 4 |
| 9 | -7.041 | 0.1 | air |  |
| 10 | 9.621 | 4.282 | 1.804 / 46.6 | element 5 |
| 11 | -5.501 | 0.01 | 1.514 / 38.8 | element 6 |
| 12 | -5.499 | 3.8 | 1.847 / 23.8 | element 7 |
| 13 | 12.446 | 1 | air |  |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.3 | air |  |
| 16 | infinity | 0.4 | 1.517 / 64.2 |  |
| 17 | infinity | 0.696 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.2 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.4 | mm | 0.0672 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 11.39 | mm | 0.0911 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 44.15 | mm | 0.353 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 14.16 | mm | 0.113 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.98 | mm | 0.0398 | printed | TABLE-US-00021 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -4.11 | mm | 0.0329 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
