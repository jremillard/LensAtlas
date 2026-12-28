# Camera lens, 7 elements, 8.04 mm, f/1.65

- lens: US9753249B2/table-26
- source: US9753249B2
- example: Table 26, TABLE-US-00026 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.04
- f_number: 1.65
- half_field_deg: 21.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image capturing
unit and electronic device". It has 7 elements with spherical surfaces only. The focal length is
8.04 mm at f/1.65, with a half field of 21.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.608 | 0.75 | 1.656 / 29.8 | element 1 |
| 2 | 4.348 | 0.942 | air |  |
| 3 | 4.976 | 3.327 | 1.826 / 35.8 | element 2 |
| 4 | 4.153 | 0.837 | air |  |
| 5 | infinity | -0.353 | air | stop |
| 6 | 6.117 | 1.813 | 1.804 / 46.6 | element 3 |
| 7 | 12.865 | 2.659 | air |  |
| 8 | -31.902 | 2.018 | 1.804 / 46.6 | element 4 |
| 9 | -6.932 | 0.1 | air |  |
| 10 | 8.299 | 3.349 | 1.805 / 46.2 | element 5 |
| 11 | -6.893 | 0.01 | 1.514 / 38.8 | element 6 |
| 12 | -6.893 | 2.534 | 1.851 / 22.3 | element 7 |
| 13 | 9.509 | 1 | air |  |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.3 | air |  |
| 16 | infinity | 0.4 | 1.517 / 64.2 |  |
| 17 | infinity | 1.016 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.04 | mm | 0.0322 | printed | TABLE-US-00026 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -14.4 | mm | 0.115 | printed | TABLE-US-00026 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 36.7 | mm | 0.294 | printed | TABLE-US-00026 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.95 | mm | 0.104 | printed | TABLE-US-00026 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 10.63 | mm | 0.085 | printed | TABLE-US-00026 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.19 | mm | 0.0415 | printed | TABLE-US-00026 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -4.38 | mm | 0.035 | printed | TABLE-US-00026 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
